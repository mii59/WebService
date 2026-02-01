//=================================================================================================================
//function buttonClicked(num) {
//    const btn = document.getElementById(`btn${num}`);
//    btn.textContent = `Нажата кнопка ${num}`;
//    const output = document.getElementById('output');
//    const inputText = document.getElementById('inputField').value;
//    output.textContent = `Вы нажали кнопку ${num}. Текст в поле: "${inputText}"`;
//}
//=================================================================================================================



//=================================================================================================================
async function buttonClicked(num) {
    const btn = document.getElementById(`btn${num}`);
    const output = document.getElementById('output');
    const inputText = document.getElementById('inputField').value;

    //if (num == 1) {
    //    if (!inputText) {
    //        output.textContent = "Пожалуйста, введите URL для парсинга.";
    //        return;
    //    }
    //    output.textContent = "Парсинг сайта... Подождите.";
    //    try {
    //        const response = await fetch('/parse', {
    //            method: 'POST',
    //            headers: {
    //                'Content-Type': 'application/json'
    //            },
    //            body: JSON.stringify({ url: inputText })
    //        });
    //        const data = await response.json();

    //        if (response.ok) {
    //            renderParsingResult(data);   //Вывод результатов на страницу в браузере
    //            downloadFullText(data);      //Вывод результатов в текстовый файл
    //        } else {
    //            output.textContent = `Ошибка: ${data.error}`;
    //        }
    //    } catch (error) {
    //        output.textContent = `Ошибка при запросе: ${error.message}`;   //'Ошибка при запросе: ' + error.message;
    //    }
    //} else {
    //    output.textContent = `Вы нажали кнопку ${num}. Текст в поле: "${inputText}"`;
    //}

    switch (num) {
        case 1:   //Парсинг сайтов
            if (!inputText) {
                output.textContent = "Пожалуйста, введите URL для парсинга.";
                return;
            }
            output.textContent = "Парсинг сайта... Подождите.";
            try {
                const response = await fetch('/parse', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({ url: inputText })
                });
                const data = await response.json();

                if (response.ok) {
                    renderParsingResult(data);   //Вывод результатов на страницу в браузере
                    downloadFullText(data);      //Вывод результатов в текстовый файл
                } else {
                    output.textContent = `Ошибка: ${data.error}`;
                }
            } catch (error) {
                output.textContent = `Ошибка при запросе: ${error.message}`;   //'Ошибка при запросе: ' + error.message;
            }
            break;
        case 2:   //Web-поиск
            if (!inputText) {
                output.textContent = "Пожалуйста, введите строку для поиска.";
                return;
            }
            output.textContent = "Поиск информации... Подождите.";
            try {
                const response = await fetch('/wsearch', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({ search_bar: inputText })
                });
                const data = await response.json();

                if (response.ok) {
                    renderSearchResult(data);   //Вывод результатов на страницу в браузере
                    downloadTF(data);      //Вывод результатов в текстовый файл
                } else {
                    output.textContent = `Ошибка: ${data.error}`;
                }
            } catch (error) {
                output.textContent = `Ошибка при запросе: ${error.message}`;   //'Ошибка при запросе: ' + error.message;
            }
            break;
        default:
            output.textContent = `Вы нажали кнопку ${num}. Текст в поле: "${inputText}"`;
    }
}
//=================================================================================================================




//=================================================================================================================
//Вывод результатов на страницу в браузере
function renderParsingResult(data) {
    const output = document.getElementById('output');
    output.innerHTML = ''; // чистим прошлый результат

    for (const key in data) {
        if (data.hasOwnProperty(key)) {
            const values = data[key];
            // Создаём заголовок для раздела, например, "Заголовки h3"
            const sectionTitle = document.createElement('h3');
            sectionTitle.textContent = key.charAt(0).toUpperCase() + key.slice(1);
            output.appendChild(sectionTitle);

            if (Array.isArray(values) && values.length > 0) {
                const ul = document.createElement('ul');
                for (const item of values) {
                    const li = document.createElement('li');
                    li.textContent = item;
                    ul.appendChild(li);
                }
                output.appendChild(ul);
            }
            else if (typeof values === 'string') {
                const ul = document.createElement('ul');
                const li = document.createElement('li');
                li.textContent = values;
                ul.appendChild(li);
                output.appendChild(ul);
            }
            else {
                const p = document.createElement('p');
                p.textContent = `Данные для "${key}" не найдены.`;
                output.appendChild(p);
            }
        }
    }
}
//=================================================================================================================



//=================================================================================================================
//Вывод результатов поиска на страницу в браузере
function renderSearchResult(results) {
    const output = document.getElementById('output');

    if (!results || results.length === 0) {
        output.textContent = "По запросу ничего не найдено.";
        return;
    }

    // Создаём список результатов
    const ul = document.createElement('ul');
    ul.style.paddingLeft = '20px';

    results.forEach(item => {
        const li = document.createElement('li');

        const a = document.createElement('a');
        a.href = item.link;
        a.textContent = item.title;
        a.target = '_blank';       // Открывать в новой вкладке
        a.rel = 'noopener noreferrer';

        li.appendChild(a);
        ul.appendChild(li);
    });

    // Очищаем предыдущий вывод и вставляем новый
    output.textContent = '';
    output.appendChild(ul);
}
//=================================================================================================================



//=================================================================================================================
//Вывод результатов в текстовый файл
function downloadFullText(data) {
    const text = data.full_text || 'Текст не найден.';

    const blob = new Blob([text], { type: 'text/plain;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    output_path = 'full_website_text.txt';
    a.download = output_path;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
}
//=================================================================================================================



//=================================================================================================================
//Сохраняет результаты поиска в файл
function downloadTF(data) {
    if (!data || data.length === 0) {
        alert("Нет данных для сохранения.");
        return;
    }

    // Формируем текст из данных
    let text = 'Результаты поиска:\n\n';
    data.forEach((item, index) => {
        text += `${index + 1}.${item.title}\n${item.link}\n\n`;
    });

    // Создаём Blob из текста
    const blob = new Blob([text], {type: 'text/plain;charset=utf-8'});
    const url = URL.createObjectURL(blob);

    // Создаём временную ссылку и кликаем по ней для скачивания
    const a = document.createElement('a');
    a.href = url;
    a.download = 'search_results.txt';
    document.body.appendChild(a);
    a.click();

    // Удаляем ссылку и освобождаем URL
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
}
//=================================================================================================================
