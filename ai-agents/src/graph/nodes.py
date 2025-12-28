class Node:
    def __init__(self, name, properties=None):
        self.name = name
        self.properties = properties if properties is not None else {}
        self.edges = []

    def add_edge(self, node):
        self.edges.append(node)

    def __repr__(self):
        return f"Node(name={self.name}, properties={self.properties})"


class ActionNode(Node):
    def __init__(self, name, action, properties=None):
        super().__init__(name, properties)
        self.action = action

    def execute(self):
        return self.action()

    def __repr__(self):
        return f"ActionNode(name={self.name}, action={self.action}, properties={self.properties})"


class ConditionNode(Node):
    def __init__(self, name, condition, properties=None):
        super().__init__(name, properties)
        self.condition = condition

    def evaluate(self):
        return self.condition()

    def __repr__(self):
        return f"ConditionNode(name={self.name}, condition={self.condition}, properties={self.properties})"