function get_savestate_infos(id) {
    var infos = document.getElementById(id);
    var currentDisplay = window.getComputedStyle(infos).display;
    if (currentDisplay === "none" || currentDisplay === "") {
        infos.style.display = "block";
    } else {
        infos.style.display = "none";
    }
}
