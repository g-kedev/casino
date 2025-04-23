function disappear_alert() {
    var alert = document.getElementsByClassName("alert")[0]
    alert.style.display = "none"
}

window.onload = function() {
    setTimeout(disappear_alert, 3500)
}
