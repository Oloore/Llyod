<script>
    let libraryName = $state("My Lovely Library");
    let search = $state("");
    let selectedGenre = $state("All");

    let books = [
        {
            id: 1,
            title: "Harry Potter",
            author: "J.K. Rowling",
            genre: "Fantasy",
            colour: "#7653A6",
            emoji: "🪄"
        },
        {
            id: 2,
            title: "The Hunger Games",
            author: "Suzanne Collins",
            genre: "Adventure",
            colour: "#B85B72",
            emoji: "🏹"
        },
        {
            id: 3,
            title: "Pride and Prejudice",
            author: "Jane Austen",
            genre: "Romance",
            colour: "#C18B9E",
            emoji: "🌹"
        },
        {
            id: 4,
            title: "Sherlock Holmes",
            author: "Arthur Conan Doyle",
            genre: "Mystery",
            colour: "#557D85",
            emoji: "🔎"
        }
    ];

    let genres = [
        "All",
        "Fantasy",
        "Adventure",
        "Romance",
        "Mystery"
    ];

    let filteredBooks = $derived(
        books.filter(book => {
            const matchesSearch =
                book.title.toLowerCase().includes(search.toLowerCase()) ||
                book.author.toLowerCase().includes(search.toLowerCase());

            const matchesGenre =
                selectedGenre === "All" ||
                book.genre === selectedGenre;

            return matchesSearch && matchesGenre;
        })
    );
</script>

<svelte:head>
    <title>My Lovely Library</title>
    <meta name="description" content="Explore your personal digital library." />
</svelte:head>

<div class="page">

    <header>
        <div class="logo">{libraryName}</div>

        <nav>
            <a href="/">Home</a>
            <a href="#library">My Library</a>
            <a href="#about">About</a>
        </nav>
    </header>

    <section class="hero">
        <div class="hero-content">
            <p class="welcome">WELCOME TO YOUR READING SPACE</p>

            <h1>Discover your next favourite book.</h1>

            <p>
                Explore stories, discover new authors and
                enjoy the magic of reading.
            </p>

            <a href="#library" class="hero-button">
                Explore Library →
            </a>
        </div>

        <div class="hero-decoration">📖</div>
    </section>

    <main id="library">

        <div class="section-heading">
            <div>
                <h2>Explore Your Library</h2>
                <p>Find something wonderful to read.</p>
            </div>

            <span>{filteredBooks.length} books found</span>
        </div>

        <input
            class="search"
            type="search"
            bind:value={search}
            placeholder="Search by book title or author..."
        />

        <div class="genres">
            {#each genres as genre}
                <button
                    class:active={selectedGenre === genre}
                    onclick={() => selectedGenre = genre}
                >
                    {genre}
                </button>
            {/each}
        </div>

        <div class="book-grid">

            {#each filteredBooks as book (book.id)}
                <article class="book-card">

                    <div
                        class="book-cover"
                        style:background={book.colour}
                    >
                        <span>{book.emoji}</span>
                        <h3>{book.title}</h3>
                    </div>

                    <div class="book-info">
                        <h3>{book.title}</h3>
                        <p>{book.author}</p>
                        <span class="genre">{book.genre}</span>
                    </div>

                </article>
            {:else}
                <p class="empty">
                    No books found. Try another search!
                </p>
            {/each}

        </div>

    </main>

    <footer id="about">
        <h3>My Lovely Library </h3>
        <p>A little corner for people who love stories.</p>
        <p>Made with love and Svelte.</p>
    </footer>

</div>

<style>
    :global(*) {
        box-sizing: border-box;
    }

    :global(body) {
        margin: 0;
        font-family: Arial, sans-serif;
        background: #faf8fd;
        color: #30243b;
    }

    .page {
        min-height: 100vh;
    }

    header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 22px 8%;
        background: white;
        flex-wrap: wrap;
        gap: 15px;
    }

    .logo {
        font-size: 22px;
        font-weight: bold;
        color: #7044a1;
    }

    nav {
        display: flex;
        gap: 25px;
    }

    nav a {
        text-decoration: none;
        color: #55465f;
    }

    nav a:hover {
        color: #8856bd;
    }

    .hero {
        background: linear-gradient(120deg, #7549a5, #a27bc5);
        color: white;
        padding: 75px 10%;
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 30px;
    }

    .hero-content {
        max-width: 570px;
    }

    .welcome {
        letter-spacing: 3px;
        font-size: 12px;
    }

    .hero h1 {
        font-size: clamp(32px, 5vw, 52px);
        line-height: 1.15;
    }

    .hero-content > p:not(.welcome) {
        line-height: 1.8;
    }

    .hero-button {
        display: inline-block;
        margin-top: 20px;
        padding: 14px 25px;
        background: white;
        color: #7044a1;
        border-radius: 25px;
        text-decoration: none;
        font-weight: bold;
    }

    .hero-decoration {
        font-size: 120px;
    }

    main {
        max-width: 1100px;
        margin: 55px auto;
        padding: 0 25px;
    }

    .section-heading {
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
    }

    .section-heading h2 {
        color: #7044a1;
        font-size: 28px;
    }

    .section-heading span {
        color: #795a96;
    }

    .search {
        width: 100%;
        padding: 16px;
        margin: 25px 0;
        border: 1px solid #ded3e9;
        border-radius: 12px;
        font-size: 15px;
    }

    .genres {
        display: flex;
        flex-wrap: wrap;
        gap: 10px;
        margin-bottom: 30px;
    }

    .genres button {
        border: none;
        background: #eee6f5;
        color: #7044a1;
        padding: 10px 20px;
        border-radius: 20px;
        cursor: pointer;
    }

    .genres button.active {
        background: #7044a1;
        color: white;
    }

    .book-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(190px, 1fr));
        gap: 25px;
    }

    .book-card {
        background: white;
        border-radius: 14px;
        overflow: hidden;
        box-shadow: 0 4px 15px #0000000d;
        transition: transform 0.2s;
    }

    .book-card:hover {
        transform: translateY(-5px);
    }

    .book-cover {
        height: 230px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        padding: 20px;
        color: white;
        text-align: center;
    }

    .book-cover span {
        font-size: 55px;
    }

    .book-cover h3 {
        font-size: 19px;
    }

    .book-info {
        padding: 15px;
    }

    .book-info h3 {
        margin: 0 0 8px;
    }

    .book-info p {
        color: #81758b;
        font-size: 14px;
    }

    .genre {
        background: #eee6f5;
        color: #7044a1;
        padding: 5px 10px;
        border-radius: 12px;
        font-size: 12px;
    }

    .empty {
        padding: 30px;
    }

    footer {
        text-align: center;
        padding: 35px;
        background: #eee6f5;
        color: #7044a1;
    }

    @media (max-width: 600px) {
        header {
            justify-content: center;
        }

        nav {
            gap: 15px;
        }

        .hero {
            padding: 50px 8%;
        }

        .hero-decoration {
            display: none;
        }
    }
</style>
