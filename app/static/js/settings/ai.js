import { loadSetting, saveSetting } from "./api.js";

export async function initializeAI() {

    // Load AI settings
    document.getElementById("ai_provider").value =
        await loadSetting("ai_provider") || "openai";

    document.getElementById("ai_model").value =
        await loadSetting("openai_model") || "gpt-5.5";

    document.getElementById("ai_api_key").value =
        await loadSetting("openai_api_key");

    document.getElementById("temperature").value =
        await loadSetting("temperature") || "0.2";

    document.getElementById("max_tokens").value =
        await loadSetting("max_tokens") || "4096";

    // -----------------------------
    // Save AI Settings
    // -----------------------------

    document
        .getElementById("saveAISettings")
        ?.addEventListener("click", async () => {

            try {

                await saveSetting(
                    "ai_provider",
                    document.getElementById("ai_provider").value,
                );

                await saveSetting(
                    "openai_model",
                    document.getElementById("ai_model").value,
                );

                await saveSetting(
                    "openai_api_key",
                    document.getElementById("ai_api_key").value,
                );

                await saveSetting(
                    "temperature",
                    document.getElementById("temperature").value,
                );

                await saveSetting(
                    "max_tokens",
                    document.getElementById("max_tokens").value,
                );

                alert("✅ AI Settings Saved Successfully");

            } catch (err) {

                console.error(err);

                alert("❌ Failed to save AI settings");

            }

        });

    // -----------------------------
    // Test AI Connection
    // -----------------------------

    document
        .getElementById("testAIConnection")
        ?.addEventListener("click", async () => {

            const button =
                document.getElementById("testAIConnection");

            button.disabled = true;
            button.innerText = "Testing...";

            try {

                const response = await fetch(
                    "/api/ai/test",
                    {
                        method: "POST",
                    }
                );

                const result = await response.json();

                if (result.success) {

                    alert("✅ " + result.message);

                } else {

                    alert("❌ " + result.message);

                }

            } catch (err) {

                console.error(err);

                alert("❌ Connection failed.");

            }

            button.disabled = false;
            button.innerText = "Test Connection";

        });

}