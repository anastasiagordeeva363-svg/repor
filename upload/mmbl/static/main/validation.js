document.addEventListener("DOMContentLoaded", function () {
    var btn = document.getElementById("Cnopka") || document.getElementById("cnopka");

    if (btn) {
        var form = btn.closest("form");
        if (form) {
            form.onsubmit = function (event) {
                function getVal(id) {
                    var el = document.getElementById(id);
                    return el ? el.value.trim() : "";
                }

                var team_name = getVal("team_name");
                var link = getVal("link");
                var isValid = true;

                if (team_name === "" || link === "") {
                    isValid = false;
                }

                for (var i = 1; i <= 5; i++) {
                    if (getVal("username_mmbl_" + i) === "" || getVal("id_mmbl_" + i) === "") {
                        isValid = false;
                        break;
                    }
                }

                if (!isValid) {
                    event.preventDefault(); 
                    alert("Заполните все поля заявки!");
                } else {
                    alert("Заявка успешно отправлена на рассмотрение!");
                }
            };
        }
    }
});