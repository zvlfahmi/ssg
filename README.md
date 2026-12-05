# zvlfahmi's SSG

A simple Static Site Generator that i made because i'm bored, i believe this is my 2nd ssg lelelel. 

## Requirements
- Python

## Dependencies
markdown, markdown-katex, markdown_del_ins

## Installation
1. Clone this repository 
```sh
git clone https://github.com/zvlfahmi/ssg.git 
```
2. Change working directory to `ssg`
```sh
cd ssg
```
3. Create venv and Install dependencies 
```sh
python -m venv .venv
source .venv/bin/activate 
pip install -r requirements.txt
```
4. Create `assets` folder, the folder structure should look like this
```sh
.
├── assets
├── main.py
├── public
├── README.md
├── requirements.txt
└── template
    ├── index.html
    └── template.html
```

## Usage:

I wrote this with simplicity in mind. There's two option, that is `-g` and `--create`

First, create a markdown file in `assets` using `--create` flag
```sh
python main.py --create
```

This will create a file `001.md`, it will increment by 1 each time you create a new markdown
```
.
├── assets
│   └── 001.md
```

Inside the newly generated `001.md` will look like this
```markdown
Title: 
Date: Month DD, YYYY
Summary: 
Image-Banner: 

{ content here }
```

- `Title` is the title of your post, this will show up in Tab Title and `<h1>`
- `Date` is the post creation date in month-day format
- `Summary` is the post description, this is optional since this only shows up in social media embed
- `Image-Banner` is also optional, this will show an image in social media embed.

Once you done writing your post, you can generate them with `-g` flag
```sh
python main.py -g
```

It will convert markdown to html and copies everything else in `assets`, for example, i have `001.md` generated from `--create` and additional `about.html`, `style.css`, and `img` folder. 
```
.
├── assets
│   ├── 001.md
│   ├── about.html
│   ├── img
│   └── style.css
├── main.py
├── public
│   ├── 001.html
│   ├── about.html
│   ├── img
│   ├── index.html
│   └── style.css
├── README.md
├── requirements.txt
└── template
    ├── index.html
    └── template.html
```

## Templating

The way this script work is basically to look up a template, find the right key and then replace them.

You can _absolutely_ change how the template look

`index.html` is your home page template, inside it there is only one key which is `## links ##`. This is the list for your published posts

`template.html` is what your post use and it has a few keys:
- `## title ##`, well it's the title of your post
- `## date ##`, the date
- `## content ##`, the content you wrote in your markdown
- `## summary ##`, and `## image-banner ##` is your website description and image embed
