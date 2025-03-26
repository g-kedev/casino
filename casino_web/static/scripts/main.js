function get_savestate_infos(id) {
    var infos = document.getElementById(id);
    var currentDisplay = window.getComputedStyle(infos).display;
    infos.style.display = currentDisplay === "block" ? "none" : "block";
}
