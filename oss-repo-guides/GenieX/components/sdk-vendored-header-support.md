# Sdk Vendored Header Support

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 17

## Responsibility and boundaries

Vendored header-only dependencies provide formatting, JSON, HTTP, and date functionality. Track provenance/license and avoid casual upstream edits.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`sdk/include/external/date.h:L200-L220`](../../../../OSS/GenieX/sdk/include/external/date.h#L200-L220) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`sdk/include/external/date.h:L200-L220`](../../../../OSS/GenieX/sdk/include/external/date.h#L200-L220) | Declarations: struct local_t {}; (L202); struct last_spec (L212); class day; (L217); class month; (L218); class year; (L219); class weekday; (L221); … 101 more |
| [`sdk/include/external/fmt/args.h:L22-L42`](../../../../OSS/GenieX/sdk/include/external/fmt/args.h#L22-L42) | Declarations: struct is_reference_wrapper<std::reference_wrapper<T>> : std::true_type {}; (L24); class dynamic_arg_list { (L43) |
| [`sdk/include/external/fmt/base.h:L339-L359`](../../../../OSS/GenieX/sdk/include/external/fmt/base.h#L339-L359) | Declarations: struct monostate { (L341); return std::is_constant_evaluated(); (L377); fmt::detail::ignore_unused((condition), (message)) (L396); : fmt::detail::assert_fail(__FILE__, __LINE__, (message))) (L401); enum class int128_opt {}; (L417); enum class uint128_opt {}; (L418); … 69 more |
| [`sdk/include/external/fmt/chrono.h:L176-L196`](../../../../OSS/GenieX/sdk/include/external/fmt/chrono.h#L176-L196) | Declarations: struct Factor (L178); struct utc_clock { (L248); struct local_t {}; (L264); struct time_zone { (L507); struct dispatcher { (L539); struct dispatcher { (L590); … 32 more |
| [`sdk/include/external/fmt/color.h:L14-L34`](../../../../OSS/GenieX/sdk/include/external/fmt/color.h#L14-L34) | Declarations: enum class color : uint32_t { (L16); enum class terminal_color : uint8_t { (L160); enum class emphasis : uint8_t { (L179); struct rgb { (L192); struct color_type { (L210); class text_style { (L236); … 10 more |
| [`sdk/include/external/fmt/compile.h:L21-L41`](../../../../OSS/GenieX/sdk/include/external/fmt/compile.h#L21-L41) | Declarations: struct is_compiled_string : std::is_base_of<compiled_string, S> {}; (L23); struct is_compiled_format<text<Char>> : std::true_type {}; (L115); struct is_compiled_format<code_unit<Char>> : std::true_type {}; (L146); struct is_compiled_format<field<Char, T, N>> : std::true_type {}; (L165); struct is_compiled_format<runtime_named_field<Char>> : std::true_type {}; (L197); struct is_compiled_format<spec_field<Char, T, N>> : std::true_type {}; (L215); … 10 more |
| [`sdk/include/external/fmt/core.h:L1-L5`](../../../../OSS/GenieX/sdk/include/external/fmt/core.h#L1-L5) | .h file, 5 lines; inspect its callers and package contract. |
| [`sdk/include/external/fmt/format-inl.h:L90-L110`](../../../../OSS/GenieX/sdk/include/external/fmt/format-inl.h#L90-L110) | Declarations: struct locale {}; (L92); template <typename Locale> auto locale_ref::get() const -> Locale { (L101); return std::system_error(ec, vformat(fmt, args)); (L166); struct compute_mul_result { (L298); struct compute_mul_parity_result { (L302); struct compute_mul_result { (L1074); … 8 more |
| [`sdk/include/external/fmt/format.h:L177-L197`](../../../../OSS/GenieX/sdk/include/external/fmt/format.h#L177-L197) | Declarations: ::fmt::detail::assert_fail(__FILE__, __LINE__, (x).what()) (L179); struct is_contiguous<std::basic_string<Char, Traits, Allocator>> (L194); struct bytes { (L295); class uint128_fallback { (L302); struct data_t { (L440); struct float128 {}; (L717); … 53 more |
| [`sdk/include/external/fmt/os.h:L144-L164`](../../../../OSS/GenieX/sdk/include/external/fmt/os.h#L144-L164) | Declarations: *       throw fmt::windows_error(GetLastError(), (L146); return std::system_category(); (L161); class buffered_file { (L174); : fmt::vprint(file_, fmt, vargs); (L219); class FMT_API file { (L231); struct FMT_API pipe { (L313); … 3 more |
| [`sdk/include/external/fmt/ostream.h:L37-L57`](../../../../OSS/GenieX/sdk/include/external/fmt/ostream.h#L37-L57) | Declarations: struct file_access_tag {}; (L39); class file_access { (L42); struct basic_ostream_formatter : formatter<basic_string_view<Char>, Char> { (L75); struct formatter<detail::streamed_view<T>, Char> (L94); *     fmt::print("Current thread id: {}\n", (L108); *                fmt::streamed(std::this_thread::get_id())); (L109); … 1 more |
| [`sdk/include/external/fmt/printf.h:L91-L111`](../../../../OSS/GenieX/sdk/include/external/fmt/printf.h#L91-L111) | Declarations: struct printf_precision_handler { (L93); struct is_zero_int { (L109); class printf_width_handler { (L203); class printf_arg_formatter : public arg_formatter<Char> { (L239); return detail::get_arg(context, arg_index); (L413); return std::fwrite(buf.data(), sizeof(Char), size, f) < size (L586); … 2 more |
| [`sdk/include/external/fmt/ranges.h:L22-L42`](../../../../OSS/GenieX/sdk/include/external/fmt/ranges.h#L22-L42) | Declarations: enum class range_format { disabled, map, set, sequence, string, debug_string }; (L24); struct has_member_fn_begin_end_t : std::false_type {}; (L56); struct has_member_fn_begin_end_t<T, void_t<decltype(*std::declval<T>().begin()), (L59); struct has_const_begin_end : std::false_type {}; (L88); struct has_mutable_begin_end : std::false_type {}; (L90); struct has_const_begin_end< (L93); … 24 more |
| [`sdk/include/external/fmt/std.h:L126-L146`](../../../../OSS/GenieX/sdk/include/external/fmt/std.h#L126-L146) | Declarations: struct is_variant_like_<std::variant<Types...>> : std::true_type {}; (L128); struct has_flip : std::false_type {}; (L214); struct has_flip<T, void_t<decltype(std::declval<T>().flip())>> (L217); struct is_bit_reference_like<std::__bit_const_reference<C>> { (L230); struct has_format_as : std::false_type {}; (L236); struct has_format_as<T, void_t<decltype(format_as(std::declval<const T&>()))>> (L238); … 20 more |
| [`sdk/include/external/fmt/xchar.h:L30-L50`](../../../../OSS/GenieX/sdk/include/external/fmt/xchar.h#L30-L50) | Declarations: struct format_string_char< (L32); struct format_string_char< (L38); return detail::get_iterator(buf, out); (L221); return detail::get_iterator(buf, out); (L244); return fmt::vformat(ts, fmt, fmt::make_wformat_args(args...)); (L331) |
| [`sdk/include/external/httplib.h:L435-L455`](../../../../OSS/GenieX/sdk/include/external/httplib.h#L435-L455) | Declarations: struct equal_to { (L437); struct hash { (L443); struct scope_exit { (L468); enum SSLVerifierResponse { (L495); enum StatusCode { (L504); struct Response; (L589); … 607 more |
| [`sdk/include/external/json.hpp:L275-L295`](../../../../OSS/GenieX/sdk/include/external/json.hpp#L275-L295) | Declarations: struct nonesuch (L277); class AlwaysVoid, (L288); struct detector (L291); struct detector<Default, void_t<Op<Args...>>, Op, Args...> (L298); struct is_detected_lazy : is_detected<Op, Args...> { }; (L308); class StringType, class BooleanType, class NumberIntegerType, \ (L2625); … 208 more |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
