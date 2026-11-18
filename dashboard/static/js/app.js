const overviewList = document.getElementById('overview-list');
const permissionList = document.getElementById('permission-list');
const networkStats = document.getElementById('network-stats');
const wifiStatus = document.getElementById('wifi-status');
const clientTable = document.getElementById('client-table');
const securityLogs = document.getElementById('security-logs');
const historyChartEl = document.getElementById('historyChart');
const roleBanner = document.getElementById('role-banner');
const currentRole = document.body.dataset.role;
const currentUser = document.body.dataset.user;
const dashboardIntro = document.getElementById('dashboard-intro');
const sensorForm = document.getElementById('sensor-form');
const thresholdForm = document.getElementById('threshold-form');
const refreshButton = document.getElementById('refresh-button');
const autoRefreshButton = document.getElementById('auto-refresh-button');
const connectionState = document.querySelector('.connection-state');
const connectionLabel = document.getElementById('connection-label');
const logSearch = document.getElementById('log-search');
const historyRange = document.getElementById('history-range');

let chartInstance = null;
let dashboardData = null;
let autoRefreshTimer = null;
let isLoading = false;
let thresholdsLoaded = false;

function applyRoleLayout(role) {
    const roleDescriptions = {
        'Administrator': 'Manage factory monitoring, sensor reporting, and alert thresholds.',
        'IT User': 'Monitor IT network health, connected clients, and security activity.',
        'OT Operator': 'Monitor factory telemetry and submit operational sensor readings.',
        'Viewer': 'Review factory health and activity with read-only access.'
    };
    document.getElementById('welcome-heading').textContent = `Welcome back, ${currentUser}`;
    dashboardIntro.textContent = roleDescriptions[role] || 'Smart Factory monitoring dashboard.';
    document.querySelectorAll('.role-panel').forEach(panel => {
        const allowedRoles = panel.dataset.roles.split(',');
        panel.hidden = !allowedRoles.includes(role);
    });
}

function renderRoleContext(data) {
    const role = data.role || 'Viewer';
    const permissions = data.permissions || [];
    const roleText = {
        'Administrator': 'Full factory administration and control access',
        'IT User': 'IT operations dashboard with monitoring access',
        'OT Operator': 'OT process telemetry and sensor submission access',
        'Viewer': 'Read-only monitoring access'
    };
    roleBanner.textContent = `${role} • ${roleText[role] || 'Read-only policy'}`;
    roleBanner.className = `role-banner ${role.toLowerCase().replace(/\s+/g, '-')}`;
    permissionList.innerHTML = permissions.map(permission => `<span class="permission-pill">${permission}</span>`).join('');
}

function renderOverview(data) {
    const overview = data.overview || {};
    document.getElementById('it-status').textContent = overview.it_zone || 'Enabled';
    document.getElementById('ot-status').textContent = overview.ot_zone || 'Active';
    document.getElementById('dmz-status').textContent = overview.dmz_zone || 'Monitored';
    document.getElementById('alert-status').textContent = overview.factory_mode || 'Secure Simulation';
    const items = [
        `Factory mode: ${overview.factory_mode || 'Secure Simulation'}`,
        `CPU: ${overview.system?.cpu_percent ?? 0}%`,
        `Memory: ${overview.system?.memory_percent ?? 0}%`,
        `Disk: ${overview.system?.disk_percent ?? 0}%`,
        `Hostname: ${overview.system?.hostname || 'N/A'}`,
    ];
    overviewList.innerHTML = items.map(item => `<li>${item}</li>`).join('');
}

function renderNetwork(data) {
    const interfaces = data.overview?.network || [];
    networkStats.innerHTML = interfaces.slice(0, 4).map(item => `
        <div class="mini-item">
            <span>${item.name}</span>
            <strong>${item.bytes_sent} / ${item.bytes_recv}</strong>
        </div>
    `).join('');
    const wifi = data.overview?.wifi || {};
    wifiStatus.innerHTML = `
        <div class="mini-item">
            <span>SSID</span>
            <strong>${wifi.ssid || 'Unknown'}</strong>
        </div>
        <div class="mini-item">
            <span>Signal</span>
            <strong>${wifi.signal_percent || 0}%</strong>
        </div>
        <div class="mini-item">
            <span>Status</span>
            <strong>${wifi.status || 'Unknown'}</strong>
        </div>
    `;
}

function renderClients(data) {
    const clients = data.clients || [];
    clientTable.innerHTML = clients.map(client => `
        <tr>
            <td>${client.name}</td>
            <td>${client.role}</td>
            <td>${client.status}</td>
        </tr>
    `).join('');
}

function renderLogs(data) {
    const logs = data.logs || [];
    const query = logSearch.value.trim().toLowerCase();
    const filteredLogs = logs.filter(item =>
        `${item.timestamp} ${item.event_type} ${item.message}`.toLowerCase().includes(query)
    ).slice(0, 8);
    securityLogs.replaceChildren();
    if (!filteredLogs.length) {
        const emptyMessage = document.createElement('p');
        emptyMessage.className = 'log-empty';
        emptyMessage.textContent = query ? 'No activity matches your filter.' : 'No recent activity.';
        securityLogs.append(emptyMessage);
        return;
    }
    filteredLogs.forEach(item => {
        const logItem = document.createElement('div');
        const timestamp = document.createElement('span');
        const message = document.createElement('div');
        logItem.className = 'log-item';
        timestamp.textContent = item.timestamp;
        message.textContent = `${item.event_type} — ${item.message}`;
        logItem.append(timestamp, message);
        securityLogs.append(logItem);
    });
}

function renderHistory(data) {
    const points = data.history || [];
    if (!historyChartEl || historyChartEl.closest('.role-panel').hidden) {
        return;
    }
    const pointLimit = Number(historyRange.value) || 30;
    const visiblePoints = points.slice(-pointLimit);
    const labels = visiblePoints.map(item => item.timestamp ? item.timestamp.substring(11, 19) : '');
    const temperatures = visiblePoints.map(item => Number(item.temperature) || 0);
    const smokeLevels = visiblePoints.map(item => Number(item.smoke) || 0);
    if (chartInstance) {
        chartInstance.destroy();
    }
    chartInstance = new Chart(historyChartEl, {
        type: 'line',
        data: {
            labels,
            datasets: [
                {
                    label: 'Temperature (°C)',
                    data: temperatures,
                    borderColor: '#137c70',
                    backgroundColor: 'rgba(19,124,112,0.10)',
                    fill: true,
                    tension: 0.3,
                    pointRadius: 2,
                    pointHoverRadius: 5,
                },
                {
                    label: 'Smoke',
                    data: smokeLevels,
                    borderColor: '#b68135',
                    backgroundColor: 'rgba(182,129,53,0.08)',
                    fill: true,
                    tension: 0.3,
                    pointRadius: 2,
                    pointHoverRadius: 5,
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            animation: { duration: 250 },
            interaction: { intersect: false, mode: 'index' },
            scales: {
                x: { grid: { display: false }, ticks: { color: '#899590', maxTicksLimit: 8 } },
                y: { beginAtZero: false, grid: { color: '#edf0ef' }, ticks: { color: '#899590' } }
            },
            plugins: {
                legend: { labels: { color: '#596763', usePointStyle: true, boxWidth: 7, padding: 18 } },
                tooltip: { backgroundColor: '#1d2b2a', padding: 10, cornerRadius: 8 }
            },
        }
    });
}

function setFormMessage(elementId, message, isError = false) {
    const element = document.getElementById(elementId);
    element.textContent = message;
    element.classList.toggle('form-error', isError);
}

function renderThresholds(thresholds) {
    if (!thresholdForm || (thresholdsLoaded && thresholdForm.contains(document.activeElement))) {
        return;
    }
    Object.entries(thresholds || {}).forEach(([name, value]) => {
        const input = thresholdForm.elements.namedItem(name);
        if (input) {
            input.value = value;
        }
    });
    thresholdsLoaded = true;
}

async function submitSensor(event) {
    event.preventDefault();
    const values = new FormData(sensorForm);
    const payload = Object.fromEntries(values.entries());
    payload.temperature = Number(payload.temperature);
    payload.smoke = Number(payload.smoke);
    try {
        const response = await fetch('/api/submit-sensor', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });
        const result = await response.json();
        if (!response.ok) {
            throw new Error(result.error || 'Unable to submit sensor reading.');
        }
        setFormMessage('sensor-message', `Reading saved. Alert status: ${result.alert_status}.`);
        loadDashboard();
    } catch (error) {
        setFormMessage('sensor-message', error.message, true);
    }
}

async function submitThresholds(event) {
    event.preventDefault();
    const payload = Object.fromEntries(new FormData(thresholdForm).entries());
    Object.keys(payload).forEach(key => { payload[key] = Number(payload[key]); });
    if (payload.temperature_warning >= payload.temperature_critical ||
        payload.smoke_warning >= payload.smoke_critical) {
        setFormMessage('threshold-message', 'Critical values must be higher than warning values.', true);
        return;
    }
    try {
        const response = await fetch('/api/thresholds', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });
        const result = await response.json();
        if (!response.ok) {
            throw new Error(result.error || 'Unable to save thresholds.');
        }
        setFormMessage('threshold-message', 'Thresholds saved.');
    } catch (error) {
        setFormMessage('threshold-message', error.message, true);
    }
}

async function loadDashboard() {
    if (isLoading) {
        return;
    }
    isLoading = true;
    refreshButton.disabled = true;
    try {
        const response = await fetch('/api/dashboard-data');
        if (!response.ok) {
            throw new Error(`Dashboard refresh failed (${response.status}).`);
        }
        const data = await response.json();
        dashboardData = data;
        renderRoleContext(data);
        renderOverview(data);
        if (!networkStats.closest('.role-panel').hidden) {
            renderNetwork(data);
        }
        if (!clientTable.closest('.role-panel').hidden) {
            renderClients(data);
            renderLogs(data);
        }
        renderThresholds(data.thresholds);
        renderHistory(data);
        connectionLabel.textContent = 'Connected';
        connectionState.classList.remove('is-error');
        document.getElementById('last-updated').textContent = new Date().toLocaleTimeString([], {
            hour: '2-digit',
            minute: '2-digit',
            second: '2-digit'
        });
    } catch (error) {
        console.error('Unable to load dashboard data', error);
        connectionLabel.textContent = 'Connection issue';
        connectionState.classList.add('is-error');
    } finally {
        isLoading = false;
        refreshButton.disabled = false;
    }
}

function startAutoRefresh() {
    window.clearInterval(autoRefreshTimer);
    autoRefreshTimer = window.setInterval(loadDashboard, 8000);
    autoRefreshButton.textContent = 'Pause updates';
    autoRefreshButton.setAttribute('aria-pressed', 'true');
}

applyRoleLayout(currentRole);
refreshButton.addEventListener('click', loadDashboard);
autoRefreshButton.addEventListener('click', () => {
    if (autoRefreshTimer) {
        window.clearInterval(autoRefreshTimer);
        autoRefreshTimer = null;
        autoRefreshButton.textContent = 'Resume updates';
        autoRefreshButton.setAttribute('aria-pressed', 'false');
        return;
    }
    startAutoRefresh();
    loadDashboard();
});
historyRange.addEventListener('change', () => {
    if (dashboardData) {
        renderHistory(dashboardData);
    }
});
logSearch.addEventListener('input', () => {
    if (dashboardData) {
        renderLogs(dashboardData);
    }
});
if (sensorForm) {
    sensorForm.addEventListener('submit', submitSensor);
}
if (thresholdForm) {
    thresholdForm.addEventListener('submit', submitThresholds);
}
startAutoRefresh();
loadDashboard();
