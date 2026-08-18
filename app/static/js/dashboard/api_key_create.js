document.addEventListener("DOMContentLoaded", () => {

    const form = document.getElementById("api-key-form");

    form.addEventListener("submit", async (e) => {

        e.preventDefault();

        const payload = {

            provider: document.getElementById("provider").value,

            name: document.getElementById("name").value,

            api_key: document.getElementById("api_key").value,

            default_model: document.getElementById("default_model").value

        };

        try {

            const response = await fetch("/api/api-keys", {

                method: "POST",

                headers: {

                    "Content-Type": "application/json"

                },

                body: JSON.stringify(payload)

            });

            if (response.ok) {

                alert("API Key created successfully.");

                window.location.href = "/dashboard/api-keys";

            } else {

                const error = await response.text();

                alert("Failed to create API Key.\n\n" + error);

            }

        }

        catch (err) {

            console.error(err);

            alert("Server connection failed.");

        }

    });

});