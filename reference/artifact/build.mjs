import * as esbuild from 'esbuild';
import fs from 'fs';
const out = await esbuild.build({ entryPoints: ['src/app.jsx'], bundle: true, write: false, format: 'iife', jsxFactory: 'React.createElement', jsxFragment: 'React.Fragment', minify: true, charset: 'utf8', target: 'es2020' });
const js = out.outputFiles[0].text.replace(/<\/script/g, '<\\/script');
const cdn = 'https://cdnjs.cloudflare.com/ajax/libs/';
fs.writeFileSync('csc-training-lab.html', `<title>CSC Training Lab</title>
<meta name="claude:search" content="A reviewer and practice app for the Philippine Civil Service Examination, Professional Level. Practice verbal, numerical, analytical and general information questions, take a timed mock exam, keep a mistake notebook with reflections and track progress. Plain academic dashboard.">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=Source+Serif+4:wght@400;600&display=swap">
<style>${fs.readFileSync('src/style.css', 'utf8')}</style>
<div id="root"><p style="padding:16px">Loading your reviewer…</p></div>
<script src="${cdn}react/18.3.1/umd/react.production.min.js"></script>
<script src="${cdn}react-dom/18.3.1/umd/react-dom.production.min.js"></script>
<script>${js}</script>
`);
