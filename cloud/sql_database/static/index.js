function display() {
    const pop = document.getElementById("pop").classList;
    pop.remove("hidden");
    pop.add("visible");
}

function hide() {
    const pop = document.getElementById("pop").classList;
    pop.remove("visible");
    pop.add("hidden");
}