document.addEventListener("DOMContentLoaded", () => {
	const myButton = document.getElementById("my-button");

	if (!myButton) {
		return;
	}

	myButton.addEventListener("click", () => {
		myButton.textContent = "Hello";
		alert("Hello");
	});
});
