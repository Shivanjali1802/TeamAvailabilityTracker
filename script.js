// Load team members when page opens
document.addEventListener("DOMContentLoaded", () => {
    loadTeam();
});


// ---------------------------
// Load Team Members
// ---------------------------

function loadTeam() {

    fetch("/team")
        .then(response => response.json())
        .then(data => {

            const table = document.getElementById("teamTable");

            table.innerHTML = "";

            data.forEach(member => {

                const statusClass = member.available ? "available" : "busy";
                const statusText = member.available ? "AVAILABLE" : "BUSY";

                const buttonClass = member.available ? "busy-btn" : "available-btn";
                const buttonText = member.available ? "Mark Busy" : "Mark Available";

                table.innerHTML += `

                <tr>

                    <td>

                        <strong>${member.name}</strong><br>

                        <span style="color:gray;">
                            ${member.role}
                        </span>

                    </td>

                    <td>

                        <span class="status ${statusClass}">

                            <span class="dot"></span>

                            ${statusText}

                        </span>

                    </td>

                    <td>

                        <button
                            class="${buttonClass}"
                            onclick="toggleStatus(${member.id})">

                            ${buttonText}

                        </button>

                    </td>

                </tr>

                `;

            });

        });

}



// ---------------------------
// Toggle Status
// ---------------------------

function toggleStatus(id) {

    fetch(`/toggle/${id}`, {

        method: "POST"

    })

    .then(response => response.json())

    .then(data => {

        if (data.success) {

            // Reload updated team list
            loadTeam();

        }

    })

    .catch(error => {

        console.error(error);

        alert("Unable to update status.");

    });

}