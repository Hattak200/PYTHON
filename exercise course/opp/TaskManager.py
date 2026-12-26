class Task :
    def __init__(self , name , description):
        self.name = name
        self.description = description
        self.statut = False


    def complete(self):
        self.statut = True


    def show(self):
        print(f'{self.name} - {self.description} - {self.statut}')


class TaskManager :
    def __init__(self):
        self.__tasks = []


    def add_task(self , name , description):
        task = Task(name , description)
        self.__tasks.append(task)
        print("task added successfully !")


    def complete_task(self , name):
        for x in self.__tasks:
            if x.name == name:
                x.complete()
                print('task completed')
                return
        print("task not founded")

    def show_task(self):
        for x in self.__tasks:
            if not self.__tasks :
                print("task not founded")
                return
            else :
                x.show()



    def count_completed(self):
        c = 0
        for task in self.__tasks:
            if task.statut == True :
                c += 1
            else :
                continue
        return c


manager = TaskManager()

manager.add_task("Study Python", "Practice OOP")
manager.add_task("Learn SQL", "Practice queries")

manager.complete_task("Study Python")

manager.show_task()

print("Completed tasks:", manager.count_completed())
