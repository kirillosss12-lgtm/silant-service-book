mkdir static\js -Force

@"
document.addEventListener('DOMContentLoaded', () => {
    const rows = document.querySelectorAll('tr.clickable-row');
    rows.forEach(row => {
        row.addEventListener('click', () => {
            const selection = window.getSelection().toString();
            if (!selection && row.dataset.href) {
                window.location.href = row.dataset.href;
            }
        });
    });

    const sortLinks = document.querySelectorAll('th a[data-sort-param]');
    sortLinks.forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const param = link.dataset.sortParam;
            const field = link.dataset.sortField;
            const url = new URL(window.location.href);
            const currentSort = url.searchParams.get(param);

            if (currentSort === field) {
                url.searchParams.set(param, '-' + field);
            } else {
                url.searchParams.set(param, field);
            }
            window.location.href = url.toString();
        });
    });
});
"@ | Out-File -FilePath static\js\main.js -Encoding utf8
