function saveNote() {

    let noteText =
        document.getElementById("note").value;

    fetch('/add_note', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            note: noteText
        })
    })
    .then(response => response.json())
    .then(data => {

        alert(data.message);

        document.getElementById("note").value = "";

        loadNotes();
    });
}

function loadNotes() {

    fetch('/notes')
    .then(response => response.json())
    .then(data => {

        let list =
            document.getElementById("notesList");

        list.innerHTML = "";

        data.forEach(note => {

            let li =
                document.createElement("li");

            li.textContent = note[1];

            list.appendChild(li);
        });
    });
}

loadNotes();