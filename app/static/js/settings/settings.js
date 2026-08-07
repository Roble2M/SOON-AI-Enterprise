import { initializeGeneral } from "./general.js";
import { initializeAI } from "./ai.js";
import { initializeSecurity } from "./security.js";
import { initializeEmail } from "./email.js";
import { initializeAppearance } from "./appearance.js";
import { initializeBackup } from "./backup.js";

document.addEventListener("DOMContentLoaded", async () => {

    await initializeGeneral();

    await initializeAI();

    initializeSecurity();
    initializeEmail();
    initializeAppearance();
    initializeBackup();

});