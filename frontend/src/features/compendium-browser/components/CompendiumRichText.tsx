import Markdown from "react-markdown";
import remarkGfm from "remark-gfm";

export function renderInlineMarkdown(text: string) {
  return (
    <Markdown remarkPlugins={[remarkGfm]} components={{ p: ({ children }) => <>{children}</> }}>
      {text}
    </Markdown>
  );
}

interface CompendiumRichTextProps {
  text: string;
  className?: string;
}

export function CompendiumRichText({
  text,
  className,
}: CompendiumRichTextProps) {
  if (!text.trim()) return null;

  return (
    <div className={className}>
      <Markdown remarkPlugins={[remarkGfm]}>{text}</Markdown>
    </div>
  );
}
