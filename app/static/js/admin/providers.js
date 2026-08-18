/*
=========================================================
SOON AI Enterprise
AI Provider Administration
Part 1
=========================================================
*/

class AIProviderManager {

    constructor() {

        this.API_URL = "/admin/api/providers";

        this.providers = [];
        this.filteredProviders = [];

        this.tableBody = document.getElementById("providerTable");

        this.searchInput = document.getElementById("searchProvider");

        this.form = document.getElementById("providerForm");

        this.modalElement =
            document.getElementById("providerModal");

        this.modal = new bootstrap.Modal(
            this.modalElement
        );

        this.editingId = null;

        this.registerEvents();

        this.loadProviders();
    }

    // =====================================================
    // Register Events
    // =====================================================

    registerEvents() {

        if (this.searchInput) {

            this.searchInput.addEventListener(
                "keyup",
                () => this.search()
            );

        }

        const saveButton =
            document.getElementById("saveProvider");

        if (saveButton) {

            saveButton.addEventListener(
                "click",
                () => this.saveProvider()
            );

        }

    }

    // =====================================================
    // Load Providers
    // =====================================================

    async loadProviders() {

        try {

            this.showLoading();

            const response =
                await fetch(this.API_URL);

            if (!response.ok) {

                throw new Error(
                    "Failed to load providers."
                );

            }

            this.providers =
                await response.json();

            this.filteredProviders =
                [...this.providers];

            this.renderTable();

        }

        catch (error) {

            console.error(error);

            this.showError(
                "Unable to load AI Providers."
            );

        }

    }

    // =====================================================
    // Render Table
    // =====================================================

    renderTable() {

        if (!this.tableBody)
            return;

        this.tableBody.innerHTML = "";

        if (
            this.filteredProviders.length === 0
        ) {

            this.tableBody.innerHTML = `
                <tr>
                    <td
                        colspan="6"
                        class="text-center text-muted py-5">

                        No AI Providers Found

                    </td>
                </tr>
            `;

            return;

        }

        this.filteredProviders.forEach(provider => {

            this.tableBody.innerHTML += `

<tr>

<td>

<strong>${provider.name}</strong>

</td>

<td>

${provider.provider_key}

</td>

<td>

${provider.default_model ?? "-"}

</td>

<td>

${provider.priority}

</td>

<td>

${provider.enabled

? `<span class="badge bg-success">

Enabled

</span>`

: `<span class="badge bg-secondary">

Disabled

</span>`

}

</td>

<td>

<button
class="btn btn-sm btn-outline-success me-2"
onclick="providerManager.testProvider('${provider.id}')"
title="Test Connection">

<i class="bi bi-wifi"></i>

</button>

<button
class="btn btn-sm btn-outline-primary me-2"
onclick="providerManager.openEditModal('${provider.id}')"
title="Edit">

<i class="bi bi-pencil"></i>

</button>

<button
class="btn btn-sm btn-outline-danger"
onclick="providerManager.deleteProvider('${provider.id}')"
title="Delete">

<i class="bi bi-trash"></i>

</button>

</td>
</tr>

`;

        });

    }

    // =====================================================
    // Search
    // =====================================================

    search() {

        const keyword =
            this.searchInput.value
            .trim()
            .toLowerCase();

        if (!keyword) {

            this.filteredProviders =
                [...this.providers];

            this.renderTable();

            return;

        }

        this.filteredProviders =
            this.providers.filter(provider => {

                return (

                    provider.name
                        .toLowerCase()
                        .includes(keyword)

                    ||

                    provider.provider_key
                        .toLowerCase()
                        .includes(keyword)

                    ||

                    (provider.default_model || "")
                        .toLowerCase()
                        .includes(keyword)

                );

            });

        this.renderTable();

    }

    // =====================================================
    // Loading
    // =====================================================

    showLoading() {

        if (!this.tableBody)
            return;

        this.tableBody.innerHTML = `

<tr>

<td colspan="6"
class="text-center py-5">

<div
class="spinner-border text-primary">

</div>

<div class="mt-2">

Loading Providers...

</div>

</td>

</tr>

`;

    }

    // =====================================================
    // Alerts
    // =====================================================

    showSuccess(message) {

        alert(message);

    }

    showError(message) {

        alert(message);

    }
    // =====================================================
    // Open Create Modal
    // =====================================================

    openCreateModal() {

        this.editingId = null;

        this.form.reset();

        document.getElementById("providerId").value = "";

        document.getElementById("priority").value = 1;

        document.getElementById("enabled").checked = true;
        document.getElementById("supports_chat").checked = true;
        document.getElementById("supports_embeddings").checked = true;
        document.getElementById("supports_streaming").checked = true;

        this.modal.show();

    }

    // =====================================================
    // Open Edit Modal
    // =====================================================

    async openEditModal(id) {

        try {

            const response =
                await fetch(`${this.API_URL}/${id}`);

            if (!response.ok) {

                throw new Error(
                    "Provider not found."
                );

            }

            const provider =
                await response.json();

            this.editingId = id;

            document.getElementById("providerId").value =
                provider.id;

            document.getElementById("name").value =
                provider.name;

            document.getElementById("provider_key").value =
                provider.provider_key;

            document.getElementById("description").value =
                provider.description || "";

            document.getElementById("api_base").value =
                provider.api_base || "";

            document.getElementById("api_key").value =
                provider.api_key || "";

            document.getElementById("default_model").value =
                provider.default_model || "";

            document.getElementById("priority").value =
                provider.priority;

            document.getElementById("enabled").checked =
                provider.enabled;

            document.getElementById("supports_chat").checked =
                provider.supports_chat;

            document.getElementById("supports_embeddings").checked =
                provider.supports_embeddings;

            document.getElementById("supports_streaming").checked =
                provider.supports_streaming;

            this.modal.show();

        }

        catch (error) {

            console.error(error);

            this.showError(
                "Unable to load provider."
            );

        }

    }


    // =====================================================
    // Test Provider
    // =====================================================

async testProvider(id) {

    try {

        const response = await fetch(
            `${this.API_URL}/${id}/test`,
            {
                method: "POST"
            }
        );

        const result = await response.json();

        if (!result.success) {

            this.showError(result.message);

            return;

        }

        this.showSuccess(

            `Connected

Provider: ${result.provider}

Model: ${result.model}

Latency: ${result.latency} ms`

        );

    }

    catch (error) {

        console.error(error);

        this.showError(
            "Connection test failed."
        );

    }

}


    // =====================================================
    // Save Provider
    // =====================================================
async saveProvider() {

    const payload = {

        name: document.getElementById("name").value,

        provider_key: document.getElementById("provider_key").value,

        api_key: document.getElementById("api_key").value,

        description: document.getElementById("description").value,

        api_base: document.getElementById("api_base").value,

        default_model: document.getElementById("default_model").value,

        priority: Number(document.getElementById("priority").value),

        enabled: document.getElementById("enabled").checked,

        supports_chat: document.getElementById("supports_chat").checked,

        supports_embeddings: document.getElementById("supports_embeddings").checked,

        supports_streaming: document.getElementById("supports_streaming").checked

    };

    console.log("PAYLOAD =", payload);

    const response = await fetch("/admin/api/providers",{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify(payload)
    });

    console.log("STATUS =", response.status);

    console.log(await response.text());
}
    // =====================================================
    // Delete Provider
    // =====================================================

    async deleteProvider(id) {

        if (

            !confirm(
                "Delete this AI Provider?"
            )

        ) {

            return;

        }

        try {

            const response = await fetch(

                `${this.API_URL}/${id}`,

                {

                    method: "DELETE"

                }

            );

            if (!response.ok) {

                throw new Error(
                    "Delete failed."
                );

            }

            this.showSuccess(
                "Provider deleted."
            );

            await this.loadProviders();

        }

        catch (error) {

            console.error(error);

            this.showError(
                "Unable to delete provider."
            );

        }

    }

}


// =====================================================
// Application
// =====================================================

const providerManager =
    new AIProviderManager();

// =====================================================
// Global Helpers
// =====================================================

window.providerManager =
    providerManager;

window.openCreateModal =
    () => providerManager.openCreateModal();

window.editProvider =
    (id) => providerManager.openEditModal(id);

window.deleteProvider =
    (id) => providerManager.deleteProvider(id);

alert("providers.js loaded");
