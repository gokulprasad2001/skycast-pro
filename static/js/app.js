// =========================
// THEME TOGGLE
// =========================

const themeToggle = document.getElementById("theme-toggle");

const savedTheme = localStorage.getItem("theme");

if(savedTheme === "dark"){
    document.body.classList.add("dark-mode");
}

if(themeToggle){

    themeToggle.addEventListener("click", () => {

        document.body.classList.toggle("dark-mode");

        localStorage.setItem(
            "theme",
            document.body.classList.contains("dark-mode")
            ? "dark"
            : "light"
        );

    });

}


// =========================
// DYNAMIC WEATHER BACKGROUND
// =========================

const dashboardSection = document.querySelector(".dashboard-section");

if(dashboardSection){

    const weatherCondition = dashboardSection.dataset.weather;

    if(weatherCondition){

        if(weatherCondition.includes("Rain")){

            document.body.classList.add("rainy-bg");

        }
        else if(weatherCondition.includes("Cloud")){

            document.body.classList.add("cloudy-bg");

        }
        else if(weatherCondition.includes("Clear")){

            document.body.classList.add("sunny-bg");

        }
        else{

            document.body.classList.add("night-bg");

        }

    }

}


// =========================
// LOADER
// =========================

window.addEventListener("load", () => {

    const loader = document.getElementById("loader");

    if(loader){

        loader.style.opacity = "0";

        setTimeout(() => {

            loader.style.display = "none";

        }, 500);

    }

});


// =========================
// TEMPERATURE CHART
// =========================

const tempCanvas = document.getElementById("tempChart");

if(tempCanvas && typeof Chart !== "undefined"){

    new Chart(tempCanvas, {

        type: "line",

        data: {

            labels: ["Mon","Tue","Wed","Thu","Fri"],

            datasets: [{

                label: "Temperature °C",

                data: [28,24,26,31,29],

                borderWidth: 3,

                tension: 0.4,

                fill: true

            }]

        },

        options: {

            responsive: true,

            maintainAspectRatio: false,

            plugins: {

                legend: {

                    labels: {

                        color: "white"

                    }

                }

            },

            scales: {

                x: {

                    ticks: {

                        color: "white"

                    },

                    grid: {

                        color: "rgba(255,255,255,0.1)"

                    }

                },

                y: {

                    ticks: {

                        color: "white"

                    },

                    grid: {

                        color: "rgba(255,255,255,0.1)"

                    }

                }

            }

        }

    });

}


// =========================
// HUMIDITY CHART
// =========================

const humidityCanvas = document.getElementById("humidityChart");

if(humidityCanvas && typeof Chart !== "undefined"){

    new Chart(humidityCanvas, {

        type: "bar",

        data: {

            labels: ["Mon","Tue","Wed","Thu","Fri"],

            datasets: [{

                label: "Humidity %",

                data: [60,70,65,55,72],

                borderWidth: 2,

                borderRadius: 10

            }]

        },

        options: {

            responsive: true,

            maintainAspectRatio: false,

            plugins: {

                legend: {

                    labels: {

                        color: "white"

                    }

                }

            },

            scales: {

                x: {

                    ticks: {

                        color: "white"

                    },

                    grid: {

                        color: "rgba(255,255,255,0.1)"

                    }

                },

                y: {

                    ticks: {

                        color: "white"

                    },

                    grid: {

                        color: "rgba(255,255,255,0.1)"

                    }

                }

            }

        }

    });

}


// =========================
// GSAP ANIMATION
// =========================

if(typeof gsap !== "undefined"){

    gsap.from(".weather-card", {

        y: 50,
        opacity: 0,
        duration: 1

    });

    gsap.from(".detail-card", {

        y: 30,
        opacity: 0,
        duration: 1,
        stagger: 0.2

    });

}


// =========================
// PARTICLES
// =========================

if(document.getElementById("particles-js") && typeof particlesJS !== "undefined"){

    particlesJS("particles-js", {

        particles: {

            number: {
                value: 40
            },

            size: {
                value: 3
            },

            move: {
                speed: 1
            },

            line_linked: {
                enable: true,
                opacity: 0.2
            }

        }

    });

}
// =========================
// CURRENT LOCATION WEATHER
// =========================

const locationBtn =
document.getElementById("location-btn");

if(locationBtn){

    locationBtn.addEventListener("click", () => {

        if(navigator.geolocation){

            navigator.geolocation.getCurrentPosition(

                (position) => {

                    const lat =
                    position.coords.latitude;

                    const lon =
                    position.coords.longitude;

                    window.location.href =
                    `/dashboard/?lat=${lat}&lon=${lon}`;

                },

                () => {

                    alert(
                        "Unable to get location."
                    );

                }

            );

        }

        else{

            alert(
                "Geolocation not supported."
            );

        }

    });

}