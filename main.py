from pyscript import display, document

def info_message(e):
    name = document.getElementById("name").value
    age = document.getElementById("age").value
    school = document.getElementById("school").value

  
    document.getElementById("output").innerHTML = ""

   
    profile_info = f"""
    Student Profile
    
    Name: {name}
    Age: {age}
    School: {school}
   
    Welcome, {name} Your school is \"{school}\"
    """

    display(profile_info, target="output")

