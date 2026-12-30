

const API_URL = "http://127.0.0.1:8000"


const content = document.getElementById("page-content")
const pageTitle = document.getElementById("page-title")
const connectionStatus = document.getElementById("connection-status");

async function apiRequest(method, endpoint, data = null) {

    const options = {
        method: method,
        headers: {
            "Content-Type": "application/json"
        }
    };

    if (data !== null) {
        options.body = JSON.stringify(data);

    }

    try {

        const response = await fetch(
            `${API_URL}${endpoint}`,
            options
        );

        const result = await response.json().catch(() => ({}));

        if (!response.ok) {

            throw new Error(
                Result.detail || `Request failed: ${response.status}`
            );
        }

        connectionStatus.textContent = "Backend connected";

        return result;
    } catch (error) {

        connectionStatus.textContent = "Backend unavailable";
        throw error;
    }
}


function setPage(title, html) {

    pageTitle.textContent = title;
    content.innerHTML = html;

    document.querySelectorAll("nav button").forEach(button => {
        button.classList.remove("active");
    });

    const activeButton =[...document.querySelectorAll("nav button")]
        .find(button => button.textContent.trim() === title);

    if (activeButton) {
        activeButton.classList.add("active");
    }
}

function showError(error) {
    content.insertAdjacentHTML(
        "afterbegin",
        `<div class="error">${escapeHTML(error.message)}</div>`
    );
}

function escapeHTML(value) {

    if (value === null || value === undefined) {
        return "";
    }

    return String(value).replace(/[&<>"']/g, character => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    })[character]);
}
function makeTable(rows, columns) {

    if (!Array.isArray(rows) || rows.length === 0) {
        return `<div class="empty">No records found.</div>`;
    }

    let html = `
        <div class="table-container">
            <table>
                <thead>
                    <tr>
    `;

    columns.forEach(column => {
        html += `<th>${escapeHTML(column.label)}</th>`;
    });

    html += `
                    </tr>
                </thead>
                <tbody>
    `;

    rows.forEach(row => {

        html += `<tr>`;

        columns.forEach(column => {
            html += `<td>${escapeHTML(row[column.key])}</td>`;
        });

        html += `</tr>`;

    });

    html += `
                </tbody>
            </table>
        </div>
    `;

    return html;
}


function formField(label, name, type = "text", required = true) {

    return `
    
        <div class="form-group">
            <label for="${name}">${label}</labe>
            <input
                id="${name}"
                name="${name}"
                type="${type}"

                ${required ? "required" : ""}

            >
        </div>
    `;
}

async function showDashboard() {
    setPage(
        "Dashboard",
        `<div class="loading">Loading business statistics...</div>`
    );


    try {

        const data = await apiRequest(
            "GET",
            "/api/dashboard"
        );

        const metrics = [
            ["Total Customer", data.total_customer],
            ["Active Customers", data.active_customer],
            ["Active Subscriptions", data.active_subscriptions],
            ["Online Routers", data.online_routers],
            ["Total Routers", data.total_routers],
            ["Monthly Revenue", `KSh ${data.monthly_revenue}`]
        ];

        let cards ="";

        metrics.forEach(([label, value]) => {


            cards +=`
                <div class="card">
                    <h3>${escapeHTML(label)}</h3>
                    <strong>${escapeHTML(value ?? 0)}</strong>
                </div>
            
            `;
 

        });

        content.innerHTML = `
            <div class="cards">${cards}</strong>

            <div class="panel">
                <h2>WAVENET Business Overview</h2>

                <p>
                    Monitor Customers, subscriptions, payments
                    and network activity from this dashboard.

                </p>

                <br>
                
                <button class="primary" onclick="showDashboard()">
                    Refresh Statistics

                </button>
            </div>

        `;
    } catch (error) {
        showError(error);
    }
}


async function showCustomers() {
    setPage(
        "CUSTOMER",
        `
        <div class="panel">
            <div class="toolbar">
                <button class="primary" onclick="showCustomerForm()">
                    Register Customer
                </button>

                <button class="secondary" onclick="showCustomers()">
                    Refresh

                </button>

            </div>

            <div id="customer-table">
                Loading customers...
            </div>

        </div>

        `
    );

    try {
        const rows = await apiRequest(
            "GET",
            "/api/customers"
        );

        document.getElementById("customer-table").innerHTML = 
            makeTable(rows, [
                {key: "id", label: "ID"},
                {key: "customer_code", label: "Customer_code"},
                {key: "full_name", label: "Full Name"},
                {key: "email", label: "Email"},
                {key: "phone", label: "Phone"},
                {key: "status", label: "Status"}
            ]);
    } catch (error) {
        showError(error);
    }
}

function showCustomerForm() {

    setPage(
        "Customers",
        `
        <div class="panel">
            <h2>Register New Customer</h2>
            
            <form id="customer-form">

                 

                <div class="form-grid>

                    ${formField("Full Name", "full_name")}

                    ${formField("Email", "email", "email", false)}

                    ${formField("Phone", "phone")}

                    ${formField("Service Address", "service_address")}

                </div>

                <div class="form-actions">

                    <button class="primary" type="submit">
                        Save Customer

                    </button>

                    <button
                        class="secondary"
                        type="button"
                        onclick="showCustomers()"

                    >
                        cancel

                    </button>

                </div>

            </form>
        </div>
            
        `
    );

    document.getElementById("customer-form")
        .addEventListener("submit", async Event => {

            Event.preventDefault();

            const form = new FormData(Event.target);

            const payload = {
                full_name: form.get("full_name"),
                email: form.get("email") || null,
                phone: form.get("phone"),
                service_address: form.get("service_address")
            };

            try {

                await apiRequest(
                    "POST",
                    "/api/customers",
                    payload
                );

                alert("Customer registered successfully.");

                showCustomers();

            } catch (error) {
                showError(error);
            }
        });
}


async function showPlans() {

    setPage(
        "Internet Plans"
        `
        <div class="panel">
            <div class="toolbar">

                <button class="primary" onclick="showPlanForm()">
                    Create Internet Plan

                </button>

                <button class="secondary" onclick="showPlans()">
                    Refresh

                </button>

            </div>
            
            <div id="plan-table">Loading plans...</div>

        </div>

        `
    );

    try {

        const rows = await apiRequest(
            "GET",
            "/api/plans"
        );

        document.getElementById("plan-table").innerHTML = 
            makeTable(rows, [
                {key: "id", label: "ID"},
                {key: "name", label: "Plan"},
                {key: "download_speed_mbps", label: "Download Mbps"},
                {key: "monthly_price", label: "Monthly Price"},
                {key: "is_active", label: "Active"}

            ]);
    } catch (error) {
        showError(error);
    }
}

function showPlanForm() {
    setPage(

        "Internet Plans",
        
        `
        <div class="panel">

            <h2>Create Internet Package</h2>

            <form id="Plan-form">

                <div class="form-grid">

                    ${formField("Plan Name", "name")}

                    ${formField("Download Speed (Mbps)", "download_speed_mbps", "number")}

                    ${formField("Upload Speed (Mbps)", "upload_speed_mbps", "number")}

                    ${formField("Monthly Price (KSh)", "monthly_price", "number")}

                    ${formField("Data Cap (GB)", "data_cap_gb", "number", false)}

                </div>

                <div class="form-actions">
                 
                    <button class="primary" type="submit">

                        Save Plan
                    </button>

                    <button
                        class="secondary"
                        type="button"
                        onclick="showPlans()"
                    >

                        cancel

                    </button>
                </div>
            </form>

        </div>

        `
    );

    document.getElementById("plan-form")
        .addEventListener("submit", async Event => {

            Event.preventDefault();

            const form = new FormData(Event.target);

            const payload = {
                name: form.get("name"),
                download_speed_mbps: Number(form.get("download_speed_mbps")),
                upload_speed_mbps: Number(form.get("upload_speed_mbps")),
                monthly_price: Number(form.get("monthly_price")),
                data_cap_gb: form.get("data_cap_gb")
                    ? Number(form.get("data_cap_gb"))
                    : null
            };

            try {
                await apiRequest(
                    "POST",
                    "/api/plans",
                    payload
                );

                alert("Internet plan created successfully.");

                showPlans();
            } catch (error) {
                showError(error);
            }
        });
}

async function showSubscriptions() {

    setPage(
        "Subscriptions",
        `
        <div class="panel'>
            
            <div class="toolbar">

                <button class="primary" onclick="showSubscriptionForm()">
                    Create Subscription

                </button>

                <button class="secondary" onclick="showSubscriptions()">
                    Refresh

                </button>

            </div>

            <div id="subscription-table">Loading subscriptions...</div>

        </div>
        `
    
    );

    try {
        const rows = await apiRequest (
            "GET",
            "/api/subscriptions"
        );
    

        document.getElementById("subscrip[tion-table").innerHTML = 
            makeTable(rows, [
                {key: "id", label: "ID"},
                {key: "customer_id", label: "Customer ID"},
                {key: "plan", label: "Plan ID"},
                {key: "start_date", label: "Start Date"},
                {key: "end_date", label: "End Date"},
                {key: "status", label: "Status"}
            ]);

        } catch (error) {
            showError(error);
        }
}

function showSubscriptionForm() {
    setPage(
        "Subscriptions",
        `
        <div class="panel">
            <h2>Assign Internet Package</h2>

            <form id="subscription-form">

                <div class="form-grid">
                    
                    ${formField("Customer ID", "customer_id", "number")}
                    ${formField("Plan ID", "plan_id", "number")}

                    ${formField("Duration (Days)", "duration_days", "number")}

                </div>

                <div class="Form-actions">

                    <button class="primary" type="submit>
                        CREATE Subscription

                    </button>

                    <button
                        class="secondary"
                        type="button"
                        onclick="showSubscriprions()"

                    >
                        Cancel
                        
                    </button>
                </div>
            </form>
        </div>
                    
        `
    );

    document.getElementById("duration_days").value = 30;


    document.getElementById("subscription-form")
        .addEventListener("submit", async Event => {

            Event.preventDefault();

            const form = new FormData(Event.target);

            const payload = {
                customer_id: Number(form.get("customer_id")),
                plan_id: Number(form.get("plan_id")),
                duration_days: Number(form.get("duration_days"))
            };

            try {

                await apiRequest(
                    "POST",
                    "/api/subscriptions",
                    payload
                );

                alert("Subscription created successfull.y");

                showSubscriptions();

            } catch (error) {
                showError(error);
            }

        });
}


async function showPayments() {

    setPage(
        "payments",
        `
        <div class="panel">

            <div class="toolbar">
            
                <button class="primary" onclick="showPaymentForm()">
                    Record Payment
                </button>

                <button class="secondary" onclick="showPayments()">
                    Refresh

                </butto>

            </div>

            <div id="payment-table">Loading payments...</div>

        </div>
        `
    );

    try {

        const rows = await apiRequest(
            "GET",
            "/api/payments"
        );

        document.getElementById("payment-table").innerHTML = 
            makeTable(rows, [
                {key: "id", label: "ID"},
                {key: "customer_id", label: "Customer ID"},
                {key: "amount", label: "Amount"},
                {key: "payment_method", label: "Method"},
                {key: "status", label: "Status"},
                {key: "reference", label: "Reference"}
            ]);
    } catch (error) {
        showError(error);
    }
}

function showPaymentForm() {

    setPage(
        "Payments",
        `
        <div class ="panel">
            <h2>Record Customer Payment</h2>

            <form id="payment-form">
                <div class="form-grid">
                    ${formField("Customer ID", "customer_id", "number")}
                    ${formField("Amount (KSh"), "amount", "number"}

                    <div class="form-group">

                        <label for="method">Payment Method</label>

                        <select id="method" name="method">

                            <option value="SIMULATED_MPESA">
                                Simulated M-Pesa

                            </option>

                            <option value="CASH">Cash</option>
                            <option value="BANK">Bank</options>

                        </select>

                    </div>
                </div>

                <div class="form-actions">

                    <button class="primary" type="submit">

                        Record Payment

                    </button>

                    <button
                        class="secondary"
                        type="button"
                        onclick="showPayments()"

                    >
                        cancel

                    </button>

                </div>

            </form>

        </div>        

        `
    );

    document.getElementById("payment-form")
        .addEventListener("submit", async Event => {

            Event.preventDefault();

            const form = new FormData(Event.target);

            const payload = {
                customer_id: Number(form.get("customer_id")),
                amount: Number(form.get("amount")),
                method: form.get("method")
            };

            try {

                await apiRequest(
                    "POST",
                    "/api/payments/simulate",
                    payload
                );

                alert("Payment recorded successfully.");

                showPayments();

            } catch (error) {
                showError(error);
            }
        });
}

async function ShowRouters() {

    setPage(
        "Routers",
        `
        <div class="panel">

            <div class="toolbar">

                <button class="primary" onclick="showRouterForm()">

                    Register Router

                </button>

                <button class="secondary" onclick="showRouters()">

                    Refresh
                </button>

            </div>
            
            <div id="router-table">Loading routers...</div>

        </div>

        `
    );

    try {

        const rows = await apiRequest(
            "GET",
            "/api/routers"
        );

        document.getElementById("router-table").innerHTML =
            makeTable(rows, [
                {key: "id", label: "ID"},
                {key: "name", label: "Router"},
                {key: "ip_address", label: "IP Adress"},
                {key: "status", label: "Status"}
            ]);
    } catch (error) {
        showError(error);
    }
    
}

function showRouterForm() {
    setPage(
        "Routers",
        `
        <div class="panel">
            <h2>Register Router</h2>
            <form id="router-form">
                
                <div class="form-grid>
                    
                    ${formField("Router Name", "name")}

                    ${formField("IP Address", "ip_address")}

                    ${formField("Location", "location")}

                </div>

                <div class="form-actions">
                    <button class="primary" type="submit">

                        Save Router

                    </button>

                    <button
                        class="secondary"
                        type="button"
                        onclick="showRouters()"

                    >
                        cancel

                    </button>

                </div>
            </form>
        </div>

        `
    );

    document.getElementById("router-form")
        .addEventListener("submit", async Event => {

            Event.preventDefault();

            const form = new FormData(Event.target);

            const payload = {
                name: form.get("name"),
                ip_address: form.get("ip_address"),
                location: form.get("location")
            };

            try {

                await apiRequest(
                    "POST",
                    "/api/routers",
                    payload
                );

                alert("Router registered successfully.");

                ShowRouters();

            } catch (error) {
                showError(error);
            }
        });
}

function showNetwork() {
    setPage(
        "Network Simulator",
        `
        <div class="panel">
            <h2>Network Operations Center</h2>

            <div class="notice">
                This development simulator generates sample router
                status changes and network events. It does not control
                physical routers.

            </div>

            <button class="primary" onclick="runNetworkSimulation()">

                Run Network Simulation

            </button>

            <div id="Simulation-result" style="margin-top:25px;">
                No simulation has been run.

            </div>
        `
    );
}

async function runNetworkSimulation() {
    const result = document.getElementById("simulation-result");

    result.textContent = "Running simulation...";

    try {

        const data = await apiRequest(
            "POST",
            "/api/simulator/network"
        );

        result.innerHTML = `
        
            <div class="notice">
                <h3>Simulation completed</h3>
                <br>
                <pre>${escapeHTML(JSON.stringify(data, null, 2))}</pre>

            </div>
        `;
    
    } catch (error) {
        result.innerHTML = `
            <div class="error">
                ${escapeHTML(error.message)}

            </div>
        `;
    }
}

function showPage(page) {

    const pages = {
        dashboard: showDashboard,
        customers: showCustomers,
        plans: showPlans,
        subscriptions: showSubscriptions,
        payments: showPayments,
        routers: ShowRouters,
        network: showNetwork
    };

    if (pages[page]) {
        pages[page]();
    }
}

async function checkBackend() {
    try {

        await apiRequest(
            "GET",
            "/health"
        );

        connectionStatus.textContent = "Backend connected";

    } catch (error) {
        connectionStatus.textContent = "Backend unavailable";
    }
}

checkBackend();
showDashboard();
