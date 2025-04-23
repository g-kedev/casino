var state_button = document.getElementsByClassName("activated-deactivated-button")[0]
var slug = document.getElementById("slug").getAttribute("name")
var id = document.getElementById("item_id").getAttribute("name")
var state = document.getElementById("state").getAttribute("name")

state = (state == "True")

function activate_deactivate() {
    state = !state;
    state_button.innerHTML = state ? "Activated" : "Deactivated";
    send_post(state, slug, id)
}

function send_post(state, slug, id) {
    const data = {
        state: state,
        slug: slug,
        id: id
    };

    fetch('/update_state', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(data)
    })
    .then(response => response.json())
    .then(data => {
        console.log('Successfull response', data);
    })
    .catch(error => {
        console.error('Error in the request:', error);
    });
}
