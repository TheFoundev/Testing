async function loadTable(endpoint, selector, fields) {
    const table = document.querySelector(`${selector} tbody`);
    table.replaceChildren();
    try {
        const response = await fetch(endpoint, { headers: { Accept: "application/json" } });
        const data = await response.json();
        if (!response.ok) throw new Error(data.error || `HTTP ${response.status}`);
        for (const item of data) {
            const row = document.createElement("tr");
            for (const field of fields) {
                const cell = document.createElement("td");
                cell.textContent = String(item[field] ?? "");
                row.appendChild(cell);
            }
            table.appendChild(row);
        }
    } catch (error) {
        const row = document.createElement("tr");
        const cell = document.createElement("td");
        cell.colSpan = fields.length;
        cell.textContent = `Unable to load ${endpoint}: ${error.message}`;
        row.appendChild(cell);
        table.appendChild(row);
    }
}

loadTable("/api/alerts", "#alertsTable", ["timestamp", "ip", "rule", "details"]);
loadTable("/api/logs", "#logsTable", ["timestamp", "level", "ip", "message"]);
