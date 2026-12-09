const API = "https://YOUR-RENDER-APP.onrender.com";

async function loadEmployees() {

    const response =
        await fetch(`${API}/employees`);

    const data =
        await response.json();

    let rows = "";

    data.forEach(emp => {

        rows += `
        <tr>
            <td>${emp.eid}</td>
            <td>${emp.name}</td>
            <td>${emp.age}</td>
            <td>${emp.salary}</td>
            <td>${emp.design}</td>
        </tr>
        `;
    });

    document.getElementById("tableBody")
        .innerHTML = rows;
}

async function addEmployee() {

    const emp = {
        eid:Number(document.getElementById("eid").value),
        name:document.getElementById("name").value,
        age:Number(document.getElementById("age").value),
        salary:Number(document.getElementById("salary").value),
        design:document.getElementById("design").value
    };

    await fetch(`${API}/employee`,{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify(emp)
    });

    loadEmployees();
}

async function updateEmployee() {

    const eid =
        document.getElementById("eid").value;

    const emp = {
        eid:Number(eid),
        name:document.getElementById("name").value,
        age:Number(document.getElementById("age").value),
        salary:Number(document.getElementById("salary").value),
        design:document.getElementById("design").value
    };

    await fetch(`${API}/employee/${eid}`,{
        method:"PUT",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify(emp)
    });

    loadEmployees();
}

async function deleteEmployee() {

    const eid =
        document.getElementById("eid").value;

    await fetch(`${API}/employee/${eid}`,{
        method:"DELETE"
    });

    loadEmployees();
}

loadEmployees();