// //////////////////////////////////////////////////////////////////////
// //
// // filename: index.js
// // author: Tom Connolly
// // description: Contains controller functionality for the index.html
// //
// //////////////////////////////////////////////////////////////////////

$("#colorPicker").on("input", function (event) {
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

$('#onOffSwitch').change(function () {
	if (this.checked) {
		toggleActivation(true, function () {
			getCurrentWorkerStates();
		});
	} else {
		toggleActivation(false, function () {

		});
		$("#settingsBox")[0].hidden = true;
	}
});

function toggleActivation(activate, successCallback) {
	axios.get(`/toggleActivation?activate=${activate}`).then((response) => {
		console.log(`Toggle activation confirmed. New state: ${activate}`);
		successCallback();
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

$('#videoEdgerActivationSwitch').change(function () {
	if (this.checked) {
		toggleVideoEdgerActivation(true, function () {
			getCurrentWorkerStates();
		});
	} else {
		toggleVideoEdgerActivation(false, function () {

		});
	}
});

function toggleVideoEdgerActivation(activate, successCallback) {
	axios.get(`/toggleVideoEdgerActivation?activate=${activate}`).then((response) => {
		console.log(`Toggle video edger activation confirmed. New state: ${activate}`);
		successCallback();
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

function getCurrentWorkerStates() {
	console.log("getCurrentWorkerStates triggered.");

	axios.get("/currentState").then((response) => {
		console.log(`System state response received. State: ${JSON.stringify(response.data, null, 4)}`);
		applyState(response.data);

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

function applyState(state) {
	console.log("applyState");
	console.log(state);
	console.log(state["rgbValue"]);
	console.log(`#${state["rgbValue"]}`);
	$('#onOffSwitch')[0].checked = state["active"];
	$("#colorPicker")[0].value = `#${state["rgbValue"]}`;
	$("#settingsBox")[0].hidden = !state["active"];
}

getCurrentWorkerStates()