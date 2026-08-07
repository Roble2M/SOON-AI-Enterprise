export async function loadSetting(key) {

    const response = await fetch(`/api/settings/${key}`);

    if (!response.ok) {
        return "";
    }

    const setting = await response.json();

    return setting.value;
}

export async function saveSetting(key, value) {

    const response = await fetch(`/api/settings/${key}`, {

        method: "PUT",

        headers: {
            "Content-Type": "application/json",
        },

        body: JSON.stringify({
            value: value,
        }),

    });

    if (!response.ok) {
        throw new Error("Unable to save setting.");
    }

    return await response.json();
}