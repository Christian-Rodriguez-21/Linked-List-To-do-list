class Task:
    def __init__(self, name):
        self.name = name
        self.complete = "incomplete"

    def __str__(self):
        return f"{self.name} - {self.complete.capitalize()}"


class Node:
    def __init__(self, value):
        self.value = value
        self.next_node = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, value):
        new_node = Node(value)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next_node:
            current = current.next_node
        current.next_node = new_node


    def get_at_position(self, position):
        current = self.head
        index = 0
        while current:
            if index == position:
                return current.value
            current = current.next_node
            index += 1
        return None


    def delete_at_position(self, position):
        if position < 0:
            return False
        current = self.head
        if position == 0 and current:
            self.head = current.next_node
            return True
        index = 0
        prev = None
        while current:
            if index == position:
                prev.next_node = current.next_node
                return True
            prev = current
            current = current.next_node
            index += 1
        return False


    def size(self):
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next_node
        return count


    def traverse(self):
        current = self.head
        tasks = []
        while current:
            tasks.append(current.value)
            current = current.next_node
        return tasks



class ToDoList:
    def __init__(self, list_name="My tasks"):
        self.list_name = list_name
        self.tasks = LinkedList()

    def add_task(self, task_name):
        task = Task(task_name)
        self.tasks.append(task)
        print(f'added task: "{task_name}"') 


    def complete_task(self, position):
        index = position - 1
        task = self.tasks.get_at_position(index)
        if task:
            task.complete = "complete"
            return True
        return False


    def remove_task(self, position):
        index = position - 1
        success = self.tasks.delete_at_position(index)
        if success:
            print(f"removed task {position}")
        else:
            print(f"could not remove task {position}")
        return success


    def view_all_tasks(self):
        print(f"\n{self.list_name}")
        print("=" * len(self.list_name))
        current = self.tasks.head
        counter = 1
        while current:
            print(f"{counter}. {current.value}")
            counter += 1
            current = current.next_node


    def view_incomplete_tasks(self):
        print("\nincomplete tasks")
        print("================")
        current = self.tasks.head
        index = 1
        while current:
            if current.value.complete == "incomplete":
                print(f"{index}. {current.value}")
            index += 1
            current = current.next_node


    def get_task_count(self):
        return self.tasks.size()


    def get_completion_stats(self):
        current = self.tasks.head
        done = 0
        total = 0
        while current:
            total += 1
            if current.value.complete == "complete":
                done += 1
            current = current.next_node
        if total == 0:
            return "0% complete"
        percent = int((done / total) * 100) 
        return f"{percent}% complete"


    def export_tasks(self):
        pass



def test_todo_list():
    print("=== testing to-do list ===")

    todo = ToDoList("school stuff")

    print("\n1. adding tasks...")
    todo.add_task("finish math homewotk")
    todo.add_task("write eassy")
    todo.add_task("science project")
    todo.add_task("read chapter 3")

    print("\n2. viewing all tasks:")
    todo.view_all_tasks()

    print("\n3. completing tasks...")
    todo.complete_task(2)
    todo.complete_task(4)

    print("\n4. viewing after completion:")
    todo.view_all_tasks()

    print("\n5. removing a task...")
    todo.remove_task(3)
    todo.view_all_tasks()

    print("\n6. testing edge cases:")
    print("complete invalid task (pos 10):", todo.complete_task(10))

    print("\n7. completion stats:")
    print(todo.get_completion_stats())

    print("\n8. incomplete tasks:")
    todo.view_incomplete_tasks()

    print("=== done ===")

test_todo_list() 
