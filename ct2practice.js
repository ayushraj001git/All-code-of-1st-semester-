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




let price = 70

if (price < 10) {
	console.log("Cheap")
} else if (price < 50) {
	console.log("Good Price")
} else if (price < 100) {
	console.log("Okay")
} else {
	console.log("Too Expensive")
}