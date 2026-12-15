import heapq

class GreedyStrategy:
    """Greedy Best-First Search: lowest heuristic value first."""

    def is_valid_assignment(course, room, time, schedule):
        """
        checks specifically if the room is already occupied during the proposed
        time slot
        """
        
        for assignment in schedule:
            if (assignment["room"] == room and assignment["time"] == time):
                return False

        return True
    
    
    
    def calulcate_cost(course, room, time, schedule):
        """
        to emulate what a greedy scheduling algorithm should look like, the cost function is able to "order" certain class schedules based on their 
        room and time. 
        """
        cost = 0
