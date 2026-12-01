const searchInput = document.getElementById("search");
const contactRows = document.querySelectorAll(".contact-item");
const noResults = document.getElementById("noResults");

searchInput.addEventListener("input", function () {
    const query = this.value.toLowerCase().trim();
    let visibleCount = 0;

    contactRows.forEach(row => {
        const matches = row.textContent.toLowerCase().includes(query);

        row.style.display = matches ? "" : "none";

        if (matches) visibleCount++;
    });

    noResults.style.display =
        visibleCount === 0 && contactRows.length > 0 ? "block" : "none";
});
