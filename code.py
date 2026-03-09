from js import document

def checkEligibility(event=None):

    registered = document.getElementById("register").value
    medical = document.getElementById("medical").value
    grade = int(document.getElementById("grade").value)
    section = document.getElementById("section").value

    result = document.getElementById("result")

    team = ""
    message = ""

    if registered == "yes" and medical == "yes" and grade >= 7 and grade <= 12:

        if (grade == 8 and section == "Emerald") or (grade == 9 and section == "Emerald") or (grade == 11 and section == "Amorsolo"):
            team = "Red Bulldogs 🐶"

        elif (grade == 8 and section == "Ruby") or (grade == 9 and section == "Ruby") or (grade == 11 and section == "Luna"):
            team = "Blue Bears 🐻"

        elif (grade == 7 and section == "Emerald") or (grade == 10 and section == "Emerald") or (grade == 12 and section == "Jose"):
            team = "Green Hornets 🐝"

        elif (grade == 7 and section == "Ruby") or (grade == 10 and section == "Ruby") or (grade == 12 and section == "Tinio"):
            team = "Yellow Tigers 🐯"

        if team != "":
            message = "Congratulations! You are eligible for Intramurals.<br>Your team is: <b>" + team + "</b>"
        else:
            message = "You are eligible, but no team was assigned."

    else:

        if registered != "yes":
            message = "❌ You must register online first."

        elif medical != "yes":
            message = "❌ You must secure a medical clearance."

        else:
            message = "❌ You are not eligible."

    result.innerHTML = message