import numpy as np
import pandas as pd 
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.model_selection import GridSearchCV
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

NUMERIC = [ "prev_enrolled", "prev_cap", "prev_n_sections","prev_was_full", "same_sem_last_year", "credits"]
CATEGORICAL = ["course_code", "dept_code", "semester"]

def split_dataset(df, test_frac=0.2):
    # Separate features and target 
    terms = np.sort(df["term_code"].unique())
    n_test = max(1, int(round(len(terms) * test_frac)))
    test_terms = terms[-n_test:]
    is_test = df["term_code"].isin(test_terms)

    X = df.drop(columns="enrolled")
    y = df["enrolled"]

    return X[~is_test], X[is_test], y[~is_test], y[is_test]

def linear_regression(X_train, y_train):
    preprocess = ColumnTransformer([
        ("num", StandardScaler(), NUMERIC), 
        ("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL),
    ])
    # Create a pipeline 
    pipeline = Pipeline([
        ("prep", preprocess), 
        ("model", LinearRegression())
    ])

    alphas = [0.00001, 0.0001, 0.001, 0.01, 0.1, 1]

    # Define the parameter grid 
    param_grid = [
        {"model": [LinearRegression()]}, 
        {"model": [Ridge()], "model__alpha" : alphas},
        {"model": [Lasso(max_iter=50000)], "model__alpha": alphas}
    ]

    # Create GridSearchCV using 5-fold cross-validation
    grid_search = GridSearchCV(
        estimator=pipeline, 
        param_grid=param_grid, 
        cv=5, 
        scoring="neg_mean_squared_error", 
        return_train_score=True
    )

    # Fit to training data 
    grid_search.fit(X_train, y_train)

    # Mean training MSE and mean validation MSE 
    results = grid_search.cv_results_

    for i in range(len(results["params"])):
        model_name = type(results["params"][i]["model"]).__name__
        alpha = results["params"][i].get("model__alpha", "n/a")
        train_mse = -results["mean_train_score"][i]
        val_mse = -results["mean_test_score"][i]
        # print(f"{model_name:<17} alpha={str(alpha):<8} "
        #      f"train MSE: {train_mse:.4f}  val MSE: {val_mse:.4f}")
        
    best_model_name = type(grid_search.best_params_["model"]).__name__
    best_alpha = grid_search.best_params_.get("model__alpha", "n/a")
    print("\nBest model: ", best_model_name)
    print("Best alpha: ", best_alpha)
    print("Best mean CV MSE: ", -grid_search.best_score_)

    return grid_search.best_estimator_

def evaluate(model, X_test, y_test):
    pred = np.clip(model.predict(X_test), 0, None)

    predictions = {
        "Lasso" : pred, 
        "Baseline: last offering" : X_test["prev_enrolled"], 
        "Baseline: same semester last year" : X_test["same_sem_last_year"],
    }

    rows = []
    for name, pred in predictions.items():
        rows.append({
            "Method": name,
            "MAE": mean_absolute_error(y_test, pred),
            "MSE": mean_squared_error(y_test, pred),
            "R^2": r2_score(y_test, pred),
        })

    results = pd.DataFrame(rows).set_index("Method").round(3)
    print(results)

def predict_next_term(model, df, next_semester):
    """ 
    Args:
        df: course_term table with lag features 
        next_semester: "Fall" or "Spring"

    Returns: 
        {course_code: predicted_enrollment
    """

    df = df.sort_values("term_code")
    last = df.groupby("course_code").tail(1).set_index("course_code")
    last_same = (df[df["semester"] == next_semester]
                 .groupby("course_code").tail(1).set_index("course_code"))
    
    X_next = pd.DataFrame({
        "course_code": last.index,
        "prev_enrolled": last["enrolled"].values,
        "prev_cap": last["cap"].values,
        "prev_n_sections": last["n_sections"].values,
        "prev_was_full": ((last["enrolled"] >= last["cap"])
                          | (last["any_closed"] == 1)).astype(int).values,
        "same_sem_last_year": last_same["enrolled"].reindex(last.index)
                                 .fillna(last["enrolled"]).values,
        "credits": last["credits"].values,
        "dept_code": last["dept_code"].values,
        "semester": next_semester,
    })

    preds = np.rint(np.clip(model.predict(X_next), 0, None)).astype(int)
    return dict(zip(X_next["course_code"], preds))