# Laboratory 6 — Written Answers

**Course:** React Native (Expo) Layout and Display Components
**Student:** Juan Dela Cruz
**Date:** December 14, 2026

---

## Q1. Why does React Native use View and Text instead of div and p?

React Native apps do not run inside a web browser, so there is no HTML document and no DOM to render. Instead of drawing HTML elements, React Native maps every component to a **real native widget** on the device: `<View>` becomes a native container view (`UIView` on iOS, `android.view.ViewGroup` on Android), and `<Text>` becomes a native text label (`UILabel`, `TextView`). Because the rendering engine only understands its own component set, tags like `<div>` and `<p>` simply do not exist there — writing them would either be treated as unknown custom components or crash.

`View` and `Text` act as a cross-platform abstraction: the same JavaScript produces genuine native UI on both platforms without a WebView. React Native also enforces the rule that **all text must be inside a `<Text>`** so the framework can measure, wrap, and style text with the native text engine — something a generic box like `div` cannot do. (On the web, `react-native-web` maps `View` back to `<div>` and `Text` to `<span>`, which is why the HTML analogy works as a mental model but not as actual markup.)

---

## Q2. Why do we use StyleSheet.create() instead of plain JavaScript objects?

1. **Validation** — `StyleSheet.create()` checks every style key while the app starts up and warns immediately about typos or invalid properties (e.g. `colour` instead of `color`), which a plain object would silently accept and only fail to render.
2. **Performance** — created styles are flattened and registered once, so each style is referenced by a small numeric ID instead of passing a large JavaScript object across the JS↔native bridge on every render. This means less data to serialize, less memory use, and less garbage collection.
3. **Immutability and reuse** — the registered styles are frozen, so a style object cannot be accidentally mutated at runtime, and one definition can be shared safely by many components.
4. **Separation of concerns** — it keeps all visual declarations in one organized block at the bottom of the file, separate from the component's rendering logic, making the code easier to read and maintain (styles written in camelCase, as required by JavaScript).

---

## Q3. What is the default flexDirection in React Native, and how is it different from the web?

The default `flexDirection` in React Native is **`"column"`**, so flex children stack **top to bottom** (vertically).

On the web, the CSS default for `flex-direction` is **`"row"`**, so flex children sit **left to right** (horizontally).

This is the opposite of the web: in React Native every `View` behaves like a column flex container by default, which is why a screen's sections naturally flow down the page. To lay children out horizontally (the web's default behavior), you must explicitly write `flexDirection: "row"` — for example in this lab's header, where the avatar and the name/course text sit side by side.

---

### Quick checklist of what was demonstrated

| Procedure step | Where in App.js |
| --- | --- |
| View + Text screen (name, course, short bio) | Header + "Short Bio" card |
| Local image `require("./assets/profile.png")` circular | `styles.avatar` (76×76, borderRadius 38) |
| Online image `source={{ uri }}` with explicit size | "Online Image" card (100% × 160) |
| All styles in `StyleSheet.create()` | `const styles = StyleSheet.create({...})` |
| Flexbox header / body / footer | `styles.header` (row), `styles.body` (flex: 1), `styles.footer` |
| ScrollView with long bio + hobbies | `<ScrollView>` with "About Me" + "Hobbies" |
| SafeAreaView + StatusBar | `react-native-safe-area-context` wrapper, `StatusBar` from `react-native` |
