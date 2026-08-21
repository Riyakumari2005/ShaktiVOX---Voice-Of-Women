
console.log("🔥 JS FILE LOADED");

document.addEventListener("DOMContentLoaded", () => {
    console.log("✅ DOM fully loaded");

    // =========================
    // REPORT PAGE ELEMENTS
    // =========================
    const reportForm = document.getElementById("reportForm");
    const responseBox = document.getElementById("responseBox");
    const getLocationBtn = document.getElementById("getLocationBtn");
    const locationInput = document.getElementById("location");
    const locationStatus = document.getElementById("locationStatus");

    // =========================
    // REPORT PAGE LOGIC
    // =========================
    if (reportForm) {
        reportForm.addEventListener("submit", async function (e) {
            e.preventDefault();

            const issue_type = document.getElementById("issue_type")?.value.trim();
            const description = document.getElementById("description")?.value.trim();
            const location = document.getElementById("location")?.value.trim();

            const reportData = {
                issue_type,
                description,
                location
            };

            console.log("📤 Sending report:", reportData);

            try {
                const response = await fetch("http://127.0.0.1:5000/api/report", {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify(reportData)
                });

                const result = await response.json();
                console.log("✅ Report API Response:", result);

                if (responseBox) {
                    responseBox.className = "response-box";
                    responseBox.style.display = "block";
                }

                if (response.ok) {
                    let extraMessage = "";

                    if (result.final_severity === "High") {
                        responseBox.classList.add("high-alert");
                        extraMessage = `
                            <br><br>🚨 <strong>High-risk situation detected!</strong><br>
                            Please move to a safer place and trigger SOS immediately.
                        `;
                    } else if (result.final_severity === "Medium") {
                        responseBox.classList.add("medium-alert");
                        extraMessage = `
                            <br><br>⚠ <strong>Moderate risk detected.</strong><br>
                            Stay alert and consider informing a trusted contact.
                        `;
                    } else {
                        responseBox.classList.add("success");
                        extraMessage = `
                            <br><br>✅ <strong>Low-risk report logged.</strong><br>
                            Stay aware and keep emergency support ready.
                        `;
                    }

                    responseBox.innerHTML = `
                        <strong>✅ Report Submitted Successfully!</strong><br>
                        <strong>Case ID:</strong> ${result.case_id}<br>
                        <strong>Status:</strong> ${result.status}<br>
                        <strong>AI Severity:</strong> ${result.final_severity}
                        ${extraMessage}
                    `;

                    reportForm.reset();

                    if (locationStatus) {
                        locationStatus.textContent = "";
                    }

                } else {
                    responseBox.classList.add("high-alert");
                    responseBox.innerHTML = `
                        <strong>❌ Error:</strong> ${result.error || "Something went wrong"}
                    `;
                }

            } catch (error) {
                console.error("❌ Report API Error:", error);

                if (responseBox) {
                    responseBox.className = "response-box high-alert";
                    responseBox.style.display = "block";
                    responseBox.innerHTML = `
                        <strong>❌ Server Error:</strong> Could not connect to backend.
                    `;
                }
            }
        });
    }

    // =========================
    // USE CURRENT LOCATION BUTTON
    // =========================
    if (getLocationBtn) {
        getLocationBtn.addEventListener("click", () => {
            console.log("📍 Location button clicked");

            if (!navigator.geolocation) {
                if (locationStatus) {
                    locationStatus.textContent = "❌ Geolocation is not supported by this browser.";
                }
                return;
            }

            if (locationStatus) {
                locationStatus.textContent = "📍 Fetching current location...";
            }

            navigator.geolocation.getCurrentPosition(
                (position) => {
                    const latitude = position.coords.latitude;
                    const longitude = position.coords.longitude;

                    if (locationInput) {
                        locationInput.value = `Lat: ${latitude}, Lng: ${longitude}`;
                    }

                    if (locationStatus) {
                        locationStatus.textContent = "✅ Current location added successfully.";
                    }

                    console.log("📍 Location fetched:", latitude, longitude);
                },
                (error) => {
                    console.error("❌ Geolocation Error:", error);

                    if (locationStatus) {
                        switch (error.code) {
                            case error.PERMISSION_DENIED:
                                locationStatus.textContent = "❌ Permission denied. Please allow location access.";
                                break;
                            case error.POSITION_UNAVAILABLE:
                                locationStatus.textContent = "❌ Location information unavailable.";
                                break;
                            case error.TIMEOUT:
                                locationStatus.textContent = "❌ Location request timed out.";
                                break;
                            default:
                                locationStatus.textContent = "❌ Unable to fetch location.";
                                break;
                        }
                    }
                }
            );
        });
    }

    // =========================
    // SOS CALCULATOR LOGIC
    // =========================
    let sosTriggered = false;
    let lastEqualPress = 0;
    let zeroPressCount = 0;

    const equalsBtn = document.getElementById("equals");

    // OPTIONAL: agar tumhare calculator me 0 button ka id="zeroBtn" hai
    const zeroBtn = document.getElementById("zeroBtn");

    if (equalsBtn) {
        equalsBtn.addEventListener("click", handleEquals);
    }

    if (zeroBtn) {
        zeroBtn.addEventListener("click", handleZeroPress);
    }

    // =========================
    // DOUBLE "=" => SOS
    // =========================
    function handleEquals() {
        const now = new Date().getTime();

        if (now - lastEqualPress < 1000) {
            triggerSOS();
        }

        lastEqualPress = now;
    }

    // =========================
    // DOUBLE "0" => LOGOUT
    // =========================
    function handleZeroPress() {
        zeroPressCount++;

        if (zeroPressCount === 2) {
            console.log("🔒 Double 0 detected → Logging out...");
            logout();
            return;
        }

        setTimeout(() => {
            zeroPressCount = 0;
        }, 1000);
    }

    // ==============================
    // 🚨 FALLBACK SOS (NO LOCATION)
    // ==============================
    async function sendSOSWithoutLocation(mode) {
        try {
            const user = JSON.parse(localStorage.getItem("user") || "{}");

            const sosData = {
                user_name: user.name || "Unknown",
                message: "🚨 Emergency! Location unavailable.",
                trigger_mode: mode,
                severity: "HIGH"
            };

            console.log("⚠️ Sending fallback SOS");

            await fetch("http://127.0.0.1:5000/api/sos", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(sosData)
            });

        } catch (error) {
            console.error("❌ Fallback SOS Error:", error);
        }
    }

    // =========================
    // TRIGGER SOS
    // =========================
    async function triggerSOS() {
        if (sosTriggered) return;
        sosTriggered = true;

        console.log("🚨 SOS STARTED");

        try {
            const user = JSON.parse(localStorage.getItem("user") || "{}");

            const userName = user.name || localStorage.getItem("username") || "Unknown User";
            const contactPhone = user.contact_phone || localStorage.getItem("contact_phone");

            // 📞 CALL ALERT (works on mobile)
            if (contactPhone) {
                window.location.href = `tel:${contactPhone}`;
            }

            // =========================
            // GET LOCATION
            // =========================
            let lat = 0;
            let lon = 0;
            let locationLink = "Location not available";

            try {
                const position = await new Promise((resolve, reject) => {
                    navigator.geolocation.getCurrentPosition(resolve, reject);
                });

                lat = position.coords.latitude;
                lon = position.coords.longitude;
                locationLink = `https://maps.google.com/?q=${lat},${lon}`;

                console.log("📍 SOS Location:", locationLink);

            } catch (err) {
                console.error("❌ Location Error:", err);
            }

            // =========================
            // STEP 1: CREATE SOS ENTRY
            // =========================
            const response = await fetch("http://127.0.0.1:5000/api/sos", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    user_name: userName,
                    message: "SOS Triggered",
                    location: locationLink,
                    latitude: lat,
                    longitude: lon,
                    trigger_mode: "double_equal"
                })
            });

            const result = await response.json();

            if (!response.ok) {
                console.error("❌ SOS ERROR:", result);
                await sendSOSWithoutLocation("double_equal");
                return;
            }

            const sosId = result.sos_id;
            console.log("✅ SOS CREATED:", sosId);

            // =========================
            // STEP 2: RECORD AUDIO
            // =========================
            let stream;

            try {
                stream = await navigator.mediaDevices.getUserMedia({ audio: true });
                console.log("🎤 Recording started...");
                await recordAudio(stream, sosId, userName, locationLink, 10000);

            } catch (err) {
                console.error("❌ MIC ERROR:", err);
            }

        } catch (err) {
            console.error("❌ SOS Trigger Error:", err);
        }

        setTimeout(() => {
            sosTriggered = false;
        }, 10000);
    }

    // =========================
    // RECORD AUDIO
    // =========================
    function recordAudio(stream, sosId, userName, locationLink, duration = 10000) {
        return new Promise((resolve) => {
            let chunks = [];
            const recorder = new MediaRecorder(stream);

            recorder.ondataavailable = (e) => {
                if (e.data.size > 0) {
                    chunks.push(e.data);
                }
            };

            recorder.start();

            setTimeout(() => {
                recorder.stop();

                recorder.onstop = async () => {
                    if (chunks.length === 0) {
                        console.error("❌ No audio recorded");
                        resolve();
                        return;
                    }

                    const blob = new Blob(chunks, { type: "audio/webm" });
                    const reader = new FileReader();

                    reader.onloadend = async () => {
                        try {
                            const uploadRes = await fetch("http://127.0.0.1:5000/api/upload_audio", {
                                method: "POST",
                                headers: {
                                    "Content-Type": "application/json"
                                },
                                body: JSON.stringify({
                                    audio: reader.result,
                                    sos_id: sosId,
                                    user_name: userName,
                                    message: "SOS Triggered",
                                    location: locationLink
                                })
                            });

                            const uploadResult = await uploadRes.json();
                            console.log("✅ AUDIO UPLOADED:", uploadResult);

                        } catch (err) {
                            console.error("❌ Upload Error:", err);
                        }

                        resolve();
                    };

                    reader.readAsDataURL(blob);

                    // 🔒 stop mic
                    stream.getTracks().forEach(track => track.stop());
                };

            }, duration);
        });
    }
});

// =========================
// NAVIGATION
// =========================
function goToSOS() {
    window.location.href = "sos.html";
}

function goToReport() {
    window.location.href = "report.html";
}

function logout() {
    localStorage.removeItem("user");
    localStorage.removeItem("username");
    localStorage.removeItem("contact_phone");
    window.location.href = "login.html";
}





// console.log("🔥 JS FILE LOADED");

// document.addEventListener("DOMContentLoaded", () => {
//     console.log("✅ DOM fully loaded");

//     // =========================
//     // 🗺️ MAP + SAFETY PREDICTION
//     // =========================
//     if (document.getElementById("map")) {

//         var map = L.map('map').setView([28.6, 77.2], 12);

//         L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
//             attribution: '© OpenStreetMap'
//         }).addTo(map);

//         navigator.geolocation.getCurrentPosition(async function(position) {

//             let lat = position.coords.latitude;
//             let lon = position.coords.longitude;

//             // Marker
//             L.marker([lat, lon]).addTo(map)
//                 .bindPopup("📍 You are here")
//                 .openPopup();

//             map.setView([lat, lon], 14);

//             // 🔥 API CALL
//             const res = await fetch("http://127.0.0.1:5000/predict", {
//                 method: "POST",
//                 headers: {
//                     "Content-Type": "application/json"
//                 },
//                 body: JSON.stringify({ lat: lat, lon: lon })
//             });

//             const data = await res.json();

//             console.log("🧠 Prediction:", data);

//             // 🔴🟢 Circle
//             L.circle([lat, lon], {
//                 color: data.risk.includes("Unsafe") ? 'red' : 'green',
//                 fillColor: data.risk.includes("Unsafe") ? 'red' : 'green',
//                 fillOpacity: 0.5,
//                 radius: data.score * 1000
//             }).addTo(map)
//               .bindPopup("Risk Level: " + data.risk)
//               .openPopup();

//             // 📦 RESULT BOX (AUTO CREATE)
//             let box = document.getElementById("resultBox");

//             if (!box) {
//                 box = document.createElement("div");
//                 box.id = "resultBox";
//                 box.style.position = "absolute";
//                 box.style.top = "80px";
//                 box.style.right = "20px";
//                 box.style.background = "white";
//                 box.style.padding = "15px";
//                 box.style.borderRadius = "10px";
//                 box.style.boxShadow = "0 0 10px rgba(0,0,0,0.2)";
//                 box.style.zIndex = "1000";
//                 document.body.appendChild(box);
//             }

//             box.innerHTML = `
//                 <h3>📍 State: ${data.state}</h3>
//                 <h2 style="color:${data.risk.includes("Unsafe") ? 'red' : 'green'}">
//                     ${data.risk}
//                 </h2>
//                 <p>Risk Score: ${data.score}</p>
//             `;

//             // 🔊 VOICE ALERT
//             if (data.risk.includes("Unsafe")) {
//                 const msg = new SpeechSynthesisUtterance("Warning! You are in unsafe area");
//                 speechSynthesis.speak(msg);
//             }

//         });
//     }

//     // =========================
//     // REPORT PAGE ELEMENTS
//     // =========================
//     const reportForm = document.getElementById("reportForm");
//     const responseBox = document.getElementById("responseBox");
//     const getLocationBtn = document.getElementById("getLocationBtn");
//     const locationInput = document.getElementById("location");
//     const locationStatus = document.getElementById("locationStatus");

//     // =========================
//     // REPORT PAGE LOGIC
//     // =========================
//     if (reportForm) {
//         reportForm.addEventListener("submit", async function (e) {
//             e.preventDefault();

//             const issue_type = document.getElementById("issue_type")?.value.trim();
//             const description = document.getElementById("description")?.value.trim();
//             const location = document.getElementById("location")?.value.trim();

//             const reportData = { issue_type, description, location };

//             try {
//                 const response = await fetch("http://127.0.0.1:5000/api/report", {
//                     method: "POST",
//                     headers: { "Content-Type": "application/json" },
//                     body: JSON.stringify(reportData)
//                 });

//                 const result = await response.json();

//                 if (responseBox) {
//                     responseBox.style.display = "block";
//                 }

//                 responseBox.innerHTML = `
//                     <strong>✅ Report Submitted</strong><br>
//                     Case ID: ${result.case_id}<br>
//                     Severity: ${result.final_severity}
//                 `;

//             } catch (error) {
//                 console.error("❌ Report Error:", error);
//             }
//         });
//     }

//     // =========================
//     // SOS LOGIC (UNCHANGED CORE)
//     // =========================
//     let sosTriggered = false;
//     let lastEqualPress = 0;

//     const equalsBtn = document.getElementById("equals");

//     if (equalsBtn) {
//         equalsBtn.addEventListener("click", () => {
//             const now = new Date().getTime();

//             if (now - lastEqualPress < 1000) {
//                 triggerSOS();
//             }

//             lastEqualPress = now;
//         });
//     }

//     async function triggerSOS() {
//         if (sosTriggered) return;
//         sosTriggered = true;

//         console.log("🚨 SOS TRIGGERED");

//         try {
//             const position = await new Promise((resolve, reject) => {
//                 navigator.geolocation.getCurrentPosition(resolve, reject);
//             });

//             const lat = position.coords.latitude;
//             const lon = position.coords.longitude;

//             await fetch("http://127.0.0.1:5000/api/sos", {
//                 method: "POST",
//                 headers: { "Content-Type": "application/json" },
//                 body: JSON.stringify({
//                     message: "SOS Triggered",
//                     latitude: lat,
//                     longitude: lon
//                 })
//             });

//         } catch (err) {
//             console.error("❌ SOS Error:", err);
//         }

//         setTimeout(() => sosTriggered = false, 10000);
//     }
// });