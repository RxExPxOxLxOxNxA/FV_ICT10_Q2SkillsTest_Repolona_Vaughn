from pyscript import display, document

clubs = {
    "Marching Band": {
        "Description": "Music performance club",
        "Meeting Time": "Tuesday & Wednesday 3:00–4:30 PM",
        "Location": "Band Room",
        "Moderator": "Mr. Emilio Alumno",
        "Members": 45
    },
    "Glee Club": {
        "Description": "Vocal and singing club",
        "Meeting Time": "Monday 3:00–5:00 PM",
        "Location": "Music Room",
        "Moderator": "Mr. Denver Martin",
        "Members": 40
    },
    "Dance Club": {
        "Description": "Dance performance and training",
        "Meeting Time": "Tuesday 3:00–5:00 PM",
        "Location": "Teatro Preciosa",
        "Moderator": "Mr. Alfred Cases",
        "Members": 35
    },
    "Math Club": {
        "Description": "Math activities and competitions",
        "Meeting Time": "Monday 2:30–3:00 PM",
        "Location": "Room 404",
        "Moderator": "Mr. Nicole Gabuya",
        "Members": 25
    },
    "Science Club": {
        "Description": "Science experiments and learning",
        "Meeting Time": "Tuesday 3:00–4:00 PM",
        "Location": "Room 404",
        "Moderator": "Ms. Jameelyn Maramag",
        "Members": 30
    }
}


# ===== SHOW CLUB INFO =====
def show_club(event):
    out = document.getElementById("club_output")
    out.innerHTML = ""

    # get selected club
    club_name = document.getElementById("club_select").value

    # no club selected
    if not club_name:
        out.innerHTML = "<p>Please select a club.</p>"
        return

    # show club info
    if club_name in clubs:
        club = clubs[club_name]
        out.innerHTML = f"""
        Club Name: {club_name}<br>
        Description: {club['Description']}<br>
        Meeting Time: {club['Meeting Time']}<br>
        Location: {club['Location']}<br>
        Moderator: {club['Moderator']}<br>
        Members: {club['Members']}
        """
    else:
        out.innerHTML = "No data found"
