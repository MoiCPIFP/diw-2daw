// 7.5.2 Configuración de PostCSS: cada plugin es una clave de "plugins"
module.exports = {
  plugins: {
    "postcss-preset-env": { stage: 2 },   // transforma CSS moderno (anidación, rangos...)
    autoprefixer: {},                       // añade prefijos según browserslist
    cssnano: {}                             // minifica
  }
};
