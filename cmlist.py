from pyscript import document

# where to save sentences about classmates
classmate_list = []

def add_student(event):
    # this gets what the user typed in the boxes
    name = document.querySelector("#name-in").value
    section = document.querySelector("#section-in").value
    subject = document.querySelector("#subject-in").value

    # this grabs the answers and puts them in a sentence
    sentence = f"Hi! I am {name} from {section}. My favorite subject is {subject}."

    # adds the sentence/answers to the list
    classmate_list.append(sentence)

    # clears the boxes for the next person to type in
    document.querySelector("#name-in").value = ""
    document.querySelector("#section-in").value = ""
    document.querySelector("#subject-in").value = ""
    
    document.querySelector("#display-area").innerText = "Added!"

def display_list(event):
   
    box = document.querySelector("#display-area")
    
    
    box.innerHTML = ""

    for person in classmate_list:
        new_text = document.createElement("p")
        new_text.innerText = person
        box.appendChild(new_text)