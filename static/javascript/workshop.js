//	J4. Two controls above the list: a dropdown with All levels, Beginner, Intermediate, and Advanced, and a checkbox labeled Only workshops with seats left. The list changes as soon as either control changes.
//	J5. The two filters work together: choosing Beginner and checking the box shows only beginner workshops that are not full.
//	J6. The count changes as in J2, like Showing 1 of 10 workshops, and when nothing matches, the page says so.
//	J7. A Clear filters button sets both controls back to where they started and shows every workshop again, in the original order.
const levelfilter = document.getElementById("level-filter");
const seatsleftonly = document.getElementById("seats-left-only");
const clearfilters = document.getElementById("clear-filters");
const workshops = document.querySelectorAll(".workshop");
const totalworkshops = workshops.length;

function updateWorkshops(){
    const selectedlevel = levelfilter.value.toLowerCase();
    const onlyopen = seatsleftonly.checked;
    const count = document.getElementById("count");
    let showing = 0;

    for (let i = 0; i < workshops.length; i++) {
        const level = workshops[i].querySelector(".level").innerHTML.trim().toLowerCase();
        const openseats = workshops[i].dataset.openSeats === 'true';
        const levelmatches = selectedlevel == "" || level == selectedlevel;
        const seatsmatches = !onlyopen || openseats;

        if (levelmatches && seatsmatches) {
            workshops[i].style.display = "";
            showing = showing + 1;
        }
        else {
            workshops[i].style.display = "none";
        }
    }
    if (showing == 0 && (selectedlevel != "" || onlyopen)) {
        count.innerHTML = "No workshops match the selected filters";
    }
    else {
        count.innerHTML = `Showing ${showing} of ${totalworkshops} workshops`;
    }
}
updateWorkshops();
levelfilter.addEventListener("change", () => {
    updateWorkshops();
})
seatsleftonly.addEventListener("change", () => {
    updateWorkshops();
})
clearfilters.addEventListener("click",()=> {
    levelfilter.value = "";
    seatsleftonly.checked = false;
    updateWorkshops();
})