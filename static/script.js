let editingId = null;


// Load students when page opens
document.addEventListener("DOMContentLoaded", function () {
    loadStudents();
});


// READ
async function loadStudents() {

    const response = await fetch("/students");

    const students = await response.json();

    const table = document.getElementById("studentTable");

    table.innerHTML = "";

    students.forEach(student => {

        const row = document.createElement("tr");

        row.innerHTML = `
            <td>${student.id}</td>

            <td>${student.name}</td>

            <td>${student.email}</td>

            <td>${student.course}</td>

            <td>

                <button
                    class="edit-btn"
                    onclick="editStudent(
                        ${student.id},
                        '${student.name}',
                        '${student.email}',
                        '${student.course}'
                    )"
                >
                    Edit
                </button>

                <button
                    class="delete-btn"
                    onclick="deleteStudent(${student.id})"
                >
                    Delete
                </button>

            </td>
        `;

        table.appendChild(row);
    });
}


// CREATE / UPDATE
async function saveStudent() {

    const name =
        document.getElementById("name").value.trim();

    const email =
        document.getElementById("email").value.trim();

    const course =
        document.getElementById("course").value.trim();


    if (!name || !email || !course) {

        alert("Please fill all fields");

        return;
    }


    const student = {
        name: name,
        email: email,
        course: course
    };


    let url = "/students";

    let method = "POST";


    // UPDATE
    if (editingId !== null) {

        url = `/students/${editingId}`;

        method = "PUT";
    }


    const response = await fetch(url, {

        method: method,

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify(student)

    });


    const result = await response.json();

    alert(result.message);


    clearForm();

    loadStudents();
}


// EDIT
function editStudent(id, name, email, course) {

    editingId = id;

    document.getElementById("name").value = name;

    document.getElementById("email").value = email;

    document.getElementById("course").value = course;
}


// DELETE
async function deleteStudent(id) {

    const confirmation =
        confirm("Are you sure you want to delete this student?");


    if (!confirmation) {
        return;
    }


    const response = await fetch(
        `/students/${id}`,
        {
            method: "DELETE"
        }
    );


    const result = await response.json();

    alert(result.message);


    loadStudents();
}


// Clear form
function clearForm() {

    document.getElementById("name").value = "";

    document.getElementById("email").value = "";

    document.getElementById("course").value = "";

    editingId = null;
}