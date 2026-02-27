document.getElementById("new_image").addEventListener('submit', async (e) => {
    e.preventDefault();
    
    let note  = document.getElementById("notification");

    let name  = document.getElementById("name");
    let i_data  = document.getElementById("data");
    let descr  = document.getElementById("description");
    let indicator = document.getElementById("indicator");


    const url = '/new';
    const new_req = {name: name.value, data: i_data.value, description: descr.value};
    const post_request = {method: "POST", headers: {'Content-Type': 'application/json'}, body: JSON.stringify(new_req)};


    try {
        const res = await fetch(url, post_request);
        const json = await res.json();

        if(json.message) {
            note.classList.remove("hide");
            note.classList.add("show");
            note.style.backgroundColor = "rgba(25, 205, 28, 0.22)";
            note.innerHTML = json.message;
            indicator.style.backgroundColor = "lime";

            setTimeout(() => {
                note.classList.remove("show");
                note.classList.add("hide");
            }, 5000);
            
        } else {
            note.classList.remove("hide");
            note.classList.add("show");
            note.style.backgroundColor = "rgba(255, 16, 16, 0.22)";
            note.innerHTML = json.error;
            indicator.style.backgroundColor = "lime";

            setTimeout(() => {
                note.classList.remove("show");
                note.classList.add("hide");
            }, 6000);
        } 
        
    } catch (err) {
        note.classList.remove("hide");
        note.classList.add("show");
        note.style.backgroundColor = "rgba(92, 59, 255, 0.3)";
        note.innerHTML = "Failed to fetch, it seems you are offline";
        indicator.style.backgroundColor = "red";

        setTimeout(() => {
        note.classList.remove("show");
        note.classList.add("hide");
        }, 9000);
    }
    
})
