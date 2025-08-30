import FreeSimpleGUI as sg
from functions import read_todo, write_todo
import time
import os
if os.path.exists("todo.txt"):
    with open("todo.txt","w") as file:
        pass
sg.theme("Black")
label = sg.Text("Type in a to-do")
input_box = sg.InputText(tooltip="Enter a todo",key="todo")
list_box = sg.Listbox(values=read_todo(), size=(45,10),
                      key="todos",enable_events=True)
add_button = sg.Button("Add")
edit_button = sg.Button("Edit")
delete_button = sg.Button("Delete")
exit_button = sg.Button("Exit")
clock = sg.Text("", key="clock")
window = sg.Window("My To-Do App",
                   layout=[[clock],[label,input_box,add_button],[list_box, edit_button,delete_button,exit_button]],
                   font=("Arial",13)) #we start method with capital letter it is a class
while True:
    event,value = window.read(timeout=200)
    window["clock"].update(value=time.strftime("%b,%d, %Y %H:%M:%S"))
    print(event)
    print(value)
    match event:
        case "Add":
            todos = read_todo()
            new_todo = value["todo"] + '\n'
            todos.append(new_todo)
            write_todo(todos)
            window["todos"].update(values=todos)
            window["todo"].update(value="")
        case "Edit":
            try:
                todos = read_todo()
                todo_to_edit = value['todos'][0]
                index = todos.index(todo_to_edit)
                new_todo = value['todo']
                todos[index] = new_todo
                write_todo(todos)
                window['todos'].update(values=todos)
                window["todo"].update(value="")
            except IndexError:
                sg.popup("Please select a todo to edit",font=("Arial",13))
        case "delete":
            try:
                todos = read_todo()
                todo_to_delete = value['todos'][0]
                todos.remove(todo_to_delete)
                write_todo(todos)
                window["todos"].update(values=todos)
                window["todo"].update(value="")
            except IndexError:
                sg.popup("Please select a todo to delete",font=("Arial",13))
        case "Exit":
            break
        case "todos":
            window['todo'].update(value=value['todos'][0])
        case sg.WINDOW_CLOSED:
            break


window.close()
