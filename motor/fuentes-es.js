// fuentes-es.js — se carga después de clip.js. Las gramáticas dibujan con nombres de familia «PuHui-*» y «LXGWWenKai-500»,
// que en huashu son fuentes chinas sin tildes, ñ, ¿ ni ¡. Aquí esos nombres apuntan a fuentes latinas (SIL OFL 1.1,
// en assets/fonts/). Para usar la tipografía de una marca, cambia el archivo de la familia que corresponda:
//   CLIP.FACES['PuHui-Heavy'] = ['MiMarca-ExtraBold.woff'];   (y copia el .woff a assets/fonts/)
(() => {
  Object.assign(CLIP.FACES, {
    'PuHui-Medium': ['Poppins-600.woff'],
    'PuHui-Bold': ['Poppins-700.woff'],
    'PuHui-Heavy': ['Poppins-800.woff'],
    'PuHui-Black': ['Poppins-800.woff'],
    'LXGWWenKai-500': ['Kalam-700.woff'],
  });
})();
