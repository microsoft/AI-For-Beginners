import vue from 'eslint-plugin-vue';

export default [
  { ignores: ['dist/**', 'playwright-report/**', 'test-results/**'] },
  ...vue.configs['flat/essential'],
  {
    files: ['**/*.{js,vue}'],
    rules: {
      'no-undef': 'error',
      'no-unused-vars': 'error',
      'vue/multi-word-component-names': 'off',
    },
  },
];
