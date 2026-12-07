// Stand-in for next/image on a static site: a plain <img>. Props are any: it only forwards whatever next/image callers pass.
export default function Image({ fill, priority, sizes, unoptimized, quality, placeholder, blurDataURL, loader, style, ...rest }: any) {
  const s = fill ? { position: 'absolute', inset: 0, width: '100%', height: '100%', ...style } : style
  return <img loading={priority ? 'eager' : 'lazy'} decoding="async" style={s} {...rest} />
}
