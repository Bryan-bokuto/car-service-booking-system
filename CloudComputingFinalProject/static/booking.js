const serviceCheckboxes = document.querySelectorAll(".service-checkbox");
const productRadios = document.querySelectorAll(".product-radio");
const totalPrice = document.getElementById("totalPrice");


function updateServiceOptions() {

    serviceCheckboxes.forEach(checkbox => {

        const serviceId = checkbox.value;
        const options = document.getElementById("options-" + serviceId);

        if (checkbox.checked) {

            options.style.display = "block";

        } else {

            options.style.display = "none";

            const radios = options.querySelectorAll(".product-radio");

            radios.forEach(radio => {
                radio.checked = false;
            });

        }

    });

    updateTotal();
}


function updateTotal() {

    let total = 0;

    productRadios.forEach(radio => {

        if (radio.checked) {
            total += Number(radio.dataset.price);
        }

    });

    totalPrice.textContent = total.toFixed(2);
}


serviceCheckboxes.forEach(checkbox => {
    checkbox.addEventListener("change", updateServiceOptions);
});


productRadios.forEach(radio => {
    radio.addEventListener("change", updateTotal);
});