// The stylesheet and licence of Oat UI.
export const NOTICES = [{ name: 'Oat UI', dir: '@knadh/oat', used: 'The stylesheet' }];

export function sheets(read) {
  const { version } = JSON.parse(read('@knadh/oat/package.json'));
  const source = read('@knadh/oat/oat.min.css').replaceAll('[role=alert]', '.aa-alert');
  const css = { source, dark: [], light: [], skip: /file-selector-button[:.[]/ };
  return [{ name: 'oat', title: `Oat UI ${version}`, css }];
}
