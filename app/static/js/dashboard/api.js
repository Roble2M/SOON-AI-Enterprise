// =============================================
// Analytics API
// =============================================

const BASE_URL = "/api/analytics";

async function request(endpoint) {

    const response = await fetch(`${BASE_URL}${endpoint}`);

    if (!response.ok) {
        throw new Error(`Request failed: ${response.status}`);
    }

    return await response.json();

}

export async function getOverview() {
    return request("/overview");
}

export async function getToday() {
    return request("/today");
}

export async function getProviders() {
    return request("/providers");
}

export async function getModels() {
    return request("/models");
}

export async function getDaily() {
    return request("/daily");
}

export async function getMonthly() {
    return request("/monthly");
}

export async function getCost() {
    return request("/cost");
}

export async function getTokens() {
    return request("/tokens");
}