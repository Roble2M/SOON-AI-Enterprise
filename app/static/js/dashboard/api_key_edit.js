const apiKeyId =
    window.location.pathname.split("/").pop();

async function loadApiKey() {

    try {

        const response =
            await fetch(`/api/api-keys/${apiKeyId}`);

        const key =
            await response.json();

        document.getElementById("provider").value =
            key.provider;

        document.getElementById("name").value =
            key.name;

        document.getElementById("api_key").value =
            key.api_key;

        document.getElementById("default_model").value =
            key.default_model ?? "";

        document.getElementById("is_active").checked =
            key.is_active;

    }

    catch (error) {

        console.error(error);

        alert("Unable to load API Key.");

    }

}


document
.getElementById("edit-api-key-form")
.addEventListener(
    "submit",
    async function(e){

        e.preventDefault();

        const payload = {

            provider:
                document.getElementById("provider").value,

            name:
                document.getElementById("name").value,

            api_key:
                document.getElementById("api_key").value,

            default_model:
                document.getElementById("default_model").value,

            is_active:
                document.getElementById("is_active").checked

        };

        try{

            const response =
                await fetch(

                    `/api/api-keys/${apiKeyId}`,

                    {

                        method:"PUT",

                        headers:{

                            "Content-Type":"application/json"

                        },

                        body:JSON.stringify(payload)

                    }

                );

            if(response.ok){

                alert("API Key updated successfully.");

                window.location.href="/dashboard/api-keys";

            }

            else{

                alert("Unable to update API Key.");

            }

        }

        catch(error){

            console.error(error);

        }

    }

);

document.addEventListener(

    "DOMContentLoaded",

    loadApiKey

);