class GraphState:
    def __init__(self):
        self.state = {}

    def save_state(self, file_path: str) -> None:
        with open(file_path, 'w') as file:
            file.write(str(self.state))

    def load_state(self, file_path: str) -> None:
        with open(file_path, 'r') as file:
            self.state = eval(file.read())

    def update_state(self, key: str, value) -> None:
        self.state[key] = value

    def get_state(self, key: str):
        return self.state.get(key, None)