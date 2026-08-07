import { loadSetting, saveSetting } from "./api.js";

export async function initializeGeneral() {

    // Load settings
    document.getElementById("app_name").value =
        await loadSetting("app_name");

    document.getElementById("company_name").value =
        await loadSetting("company_name");

    document.getElementById("company_website").value =
        await loadSetting("company_website");

    document.getElementById("support_email").value =
        await loadSetting("support_email");

    document.getElementById("company_phone").value =
        await loadSetting("company_phone");

    document.getElementById("timezone").value =
        await loadSetting("timezone") || "Africa/Mogadishu";

    document.getElementById("company_address").value =
        await loadSetting("company_address");

    // Save button
    document
        .getElementById("saveGeneralSettings")
        ?.addEventListener("click", async () => {

            try {

                await saveSetting(
                    "app_name",
                    document.getElementById("app_name").value,
                );

                await saveSetting(
                    "company_name",
                    document.getElementById("company_name").value,
                );

                await saveSetting(
                    "company_website",
                    document.getElementById("company_website").value,
                );

                await saveSetting(
                    "support_email",
                    document.getElementById("support_email").value,
                );

                await saveSetting(
                    "company_phone",
                    document.getElementById("company_phone").value,
                );

                await saveSetting(
                    "timezone",
                    document.getElementById("timezone").value,
                );

                await saveSetting(
                    "company_address",
                    document.getElementById("company_address").value,
                );

                alert("✅ General Settings Saved Successfully");

            } catch (err) {

                alert("❌ Failed to save settings");

                console.error(err);

            }

        });

}