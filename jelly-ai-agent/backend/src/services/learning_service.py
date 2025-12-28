# learning_service.py

class LearningService:
    def __init__(self):
        self.user_interactions = []
        self.custom_commands = {}
        self.learning_metrics = {
            'total_interactions': 0,
            'successful_interactions': 0,
            'failed_interactions': 0
        }

    def log_interaction(self, user_input, response, success):
        self.user_interactions.append({
            'user_input': user_input,
            'response': response,
            'success': success
        })
        self.learning_metrics['total_interactions'] += 1
        if success:
            self.learning_metrics['successful_interactions'] += 1
        else:
            self.learning_metrics['failed_interactions'] += 1

    def add_custom_command(self, command_name, command_function):
        self.custom_commands[command_name] = command_function

    def get_learning_metrics(self):
        return self.learning_metrics

    def retrieve_interactions(self):
        return self.user_interactions

    def clear_interactions(self):
        self.user_interactions.clear()
        self.learning_metrics = {
            'total_interactions': 0,
            'successful_interactions': 0,
            'failed_interactions': 0
        }