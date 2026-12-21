import {build} from 'esbuild';import {mkdir,copyFile} from 'node:fs/promises';
await mkdir('dist',{recursive:true});for(const name of ['index.html','style.css','studio.css','borough.css','logo.svg'])await copyFile('src/'+name,'dist/'+name);
await copyFile('tools/git_history.py','dist/git_history.py');
await build({entryPoints:['src/app.js'],outfile:'dist/app.js',bundle:true,format:'iife',minify:true,platform:'browser',sourcemap:false,legalComments:'linked'});
