import numpy as np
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
        print(f"{model_name:<17} alpha={str(alpha):<8} "
              f"train MSE: {train_mse:.4f}  val MSE: {val_mse:.4f}")
        
    best_model_name = type(grid_search.best_params_["model"]).__name__
    best_alpha = grid_search.best_params_.get("model__alpha", "n/a")
    print("\nBest model: ", best_model_name)
    print("Best alpha: ", best_alpha)
    print("Best mean CV MSE: ", -grid_search.best_score_)

    return grid_search.best_estimator_

def evaluate(model, X_test, y_test):
    pred = np.clip(model.predict(X_test), 0, None)
    print(f"Test MAE: {mean_absolute_error(y_test, pred):.2f}")
    print(f"Test MSE: {mean_squared_error(y_test, pred):.2f}")
    print(f"Test R^2: {r2_score(y_test, pred):.3f}")
    # Baseline: predict "same as last time"
    print(f"Baseline MAE: {mean_absolute_error(y_test, X_test['prev_enrolled']):.2f}")
