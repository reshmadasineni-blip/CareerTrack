

const names = {{ students | map(attribute='name') | list | tojson }};
const cgpas = {{ students | map(attribute='cgpa') | list | tojson }};

const placedCount = {{ placed }};
const unplacedCount = {{ total - placed }};

// Student Performance Chart
new Chart(document.getElementById("performanceChart"), {
    type: "bar",
    data: {
        labels: names,
        datasets: [{
            label: "CGPA",
            data: cgpas,
            backgroundColor: "#3b82f6",
            borderRadius: 6
        }]
    },
    options: {
        responsive: true,
        scales: {
            y: {
                beginAtZero: true,
                max: 10
            }
        }
    }
});

// Placement Overview Chart
new Chart(document.getElementById("placementChart"), {
    type: "doughnut",
    data: {
        labels: ["Placed", "Not Placed"],
        datasets: [{
            data: [placedCount, unplacedCount],
            backgroundColor: ["#16a34a", "#f97316"]
        }]
    },
    options: {
        responsive: true
    }
});
