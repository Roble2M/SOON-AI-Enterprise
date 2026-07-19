async function loadDocuments() {

    const response = await fetch("/documents");

    const result = await response.json();

    const table = document.getElementById("documents-table");

    table.innerHTML = "";

    result.data.forEach(doc => {

        table.innerHTML += `
            <tr>
                <td>${doc.original_name}</td>
                <td>${doc.category}</td>
                <td>${doc.file_type}</td>
                <td>${doc.file_size}</td>

                <td>
                    <button class="btn btn-sm btn-primary">
                        View
                    </button>
                </td>

            </tr>
        `;

    });

}

loadDocuments();