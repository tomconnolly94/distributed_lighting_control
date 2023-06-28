// //////////////////////////////////////////////////////////////////////
// //
// // filename: index.js
// // author: Tom Connolly
// // description: Contains controller functionality for the index.html
// //
// //////////////////////////////////////////////////////////////////////

$("#colorPicker").on("input", function(event) {
	let colour = event.target.value.replace("#", "");
	console.log(`Colour change event triggered. New colour: ${colour}`);

	axios.get(`/updateColour?colour=${colour}`).then((response) => {
		console.log(`Colour change event confirmed. New colour: ${colour}`);
	}).catch(function (error) {
		if (error.response) {
			// The request was made and the server responded with a status code
			// that falls out of the range of 2xx
			console.log(error.response.data);
			console.log(error.response.status);
			console.log(error.response.headers);
		} else if (error.request) {
			// The request was made but no response was received
			console.log(error.request);
		} else {
			// Something happened in setting up the request that triggered an Error
			console.log('Error', error.message);
		};
	});
});

$('#onOffSwitch').change(function() {
    if (this.checked) {
		toggleActivation(true);
    } else {
		toggleActivation(false);
    }
});

function toggleActivation(activate){
	console.log(`Toggle activation triggered. New state: ${activate}`);

	axios.get(`/toggleActivation?activate=${activate}`).then((response) => {
		console.log(`Toggle activation confirmed. New state: ${activate}`);
	}).catch(function (error) {
		if (error.response) {
			// The request was made and the server responded with a status code
			// that falls out of the range of 2xx
			console.log(error.response.data);
			console.log(error.response.status);
			console.log(error.response.headers);
		} else if (error.request) {
			// The request was made but no response was received
			console.log(error.request);
		} else {
			// Something happened in setting up the request that triggered an Error
			console.log('Error', error.message);
		};
	});
}