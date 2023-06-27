// //////////////////////////////////////////////////////////////////////
// //
// // filename: index.js
// // author: Tom Connolly
// // description: Contains controller functionality for the index.html
// //
// //////////////////////////////////////////////////////////////////////

$("#colorPicker").on("input", updateFirst);

function updateFirst(event) {
	let colour = event.target.value.replace("#", "");
	console.log(`colour changed to ${colour}`);

	axios.get(`/updateColour?colour=${colour}`).then((response) => {
		console.log(`colour change event successfully sent. New colour: ${colour}`);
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
