import { authHeaders } from "../auth/auth.js";

const API_BASE = "/api/analytics";

async function request(endpoint) {

    const response = await fetch(`${API_BASE}${endpoint}`);

    if (!response.ok) {
        throw new Error(`HTTP ${response.status} - ${endpoint}`);
    }

    return await response.json();

}

// --------------------------------------------
// Overview
// --------------------------------------------

export async function getOverview() {

    return request("/overview");

}

// --------------------------------------------
// Dashboard Overview
// --------------------------------------------

export async function getDashboardOverview() {

    const response =
        await fetch(
            "/api/dashboard/overview",
            {
                method: "GET",

                headers: {
                    "Accept": "application/json",
                    ...authHeaders(),
                },

                credentials: "include",
            }
        );

    if (!response.ok) {

        throw new Error(
            `HTTP ${response.status} - /api/dashboard/overview`
        );

    }

    return await response.json();

}
// --------------------------------------------
// Providers
// --------------------------------------------

export async function getProviders() {

    return request("/providers");

}

// --------------------------------------------
// Models
// --------------------------------------------

export async function getModels() {

    return request("/models");

}

// --------------------------------------------
// Today's Usage
// --------------------------------------------

export async function getToday() {

    return request("/today");

}

// --------------------------------------------
// Cost
// --------------------------------------------

export async function getCost() {

    return request("/cost");

}

// --------------------------------------------
// Daily Statistics
// --------------------------------------------

export async function getDaily() {

    return request("/daily");

}

// --------------------------------------------
// Token Statistics
// --------------------------------------------

export async function getTokens() {

    return request("/tokens");

}

// --------------------------------------------
// Monthly Statistics
// --------------------------------------------

export async function getMonthly() {

    return request("/monthly");

}

// --------------------------------------------
// Latency
// --------------------------------------------

export async function getLatency() {

    return request("/latency");

}