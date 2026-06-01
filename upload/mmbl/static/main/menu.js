window.onload = function () {
    var btn = document.getElementById("Cnopka"); // Обрати внимание на заглавную "C", в HTML должно быть так же id="Cnopka"

    if (btn) {
        btn.onclick = function (event) {
            event.preventDefault();
            window.location.href = "/append/";
        }; // Закрыли функцию клика
    } // Закрыли условие if
}; // Закрыли window.onload