//	J1. A text box above the list. As a person types, without pressing Enter or a button, the list shows only the plants whose name, light, or description contains what they typed. Case doesn't matter, and part of a word matches: FERN and ern both find a plant named Boston Fern.
//	J2. The count changes to say how many are showing, like Showing 2 of 10 plants. When nothing matches, the page says so, like No plants match "cactus", instead of showing an empty list.
//	J3. Clearing the box shows every plant again, in the original order, with the original count.
const searchinput = document.getElementById('plant-search');
const plants = document.querySelectorAll(".plant");
const totalplants = plants.length;

function updatePlants() {
    const query = searchinput.value.trim().toLowerCase();
    const count = document.getElementById("count")
    let showing = 0;

    for (let i = 0; i < plants.length; i++) {
        const name = plants[i].querySelector("h3").innerHTML.toLowerCase();
        const light = plants[i].querySelector(".light").innerHTML.toLowerCase();
        const description = plants[i].querySelector(".description").innerHTML.toLowerCase();
        if (query == "" || name.includes(query) || light.includes(query) || description.includes(query)) {
            plants[i].style.display = "";
            showing = showing + 1;
        }
        else {
            plants[i].style.display = "none";
        }
    }
    if (query != "" && showing == 0){
        count.innerHTML = `No plants match "${searchinput.value.trim()}"`;
    }
    else {
        count.innerHTML = `Showing ${showing} of ${totalplants} plants`;
    }
}
updatePlants();
searchinput.addEventListener("input", () => {
    updatePlants();
});