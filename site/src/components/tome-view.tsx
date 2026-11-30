import Link from "next/link";
import { type tomeGroups, divisionCountLabel, pageSpan } from "@/lib/content";
import { Illumination, CrossDivider } from "@/components/decorations";
import { AttributionStatus } from "@/components/attribution-status";

/** "Classis I. Opuscula mystica" → Classis I. *Opuscula mystica* */
export function ClassisHeading({ classis, className = "section-title" }: { classis: string; className?: string }) {
  const m = classis.match(/^(Classis [IVX]+\.)\s*(.+)$/);
  return (
    <div className={className}>
      {m ? (
        <>
          {m[1]} <em>{m[2]}</em>
        </>
      ) : (
        classis
      )}
    </div>
  );
}

export function TomeView({ tome }: { tome: ReturnType<typeof tomeGroups>[number] }) {
  return (
    <div>
      <Link href="/browse" className="back-link">
        &larr; All Books
      </Link>
      <div
        style={{
          display: "flex",
          alignItems: "center",
          gap: "1rem",
          marginBottom: "1rem",
        }}
      >
        <Illumination size={50} letter={tome.initial} />
        <h2 className="h2">{tome.title}</h2>
      </div>
      <CrossDivider />
      <div className="section-title">Works</div>
      {tome.works.map((work, i) => (
        <div key={work.id}>
        {/* Vol VII ruling 162: the Appendix works stand under their own
            heading after the tome's genuine works. */}
        {work.appendix && !tome.works[i - 1]?.appendix && (
          <div className="section-title">Appendix</div>
        )}
        {/* Vol VIII ruling 6: a class heading over each run of works. */}
        {work.classis && work.classis !== tome.works[i - 1]?.classis && (
          <ClassisHeading classis={work.classis} />
        )}
        <Link href={work.path} className="card-link">
          <div className="card">
            <div style={{ display: "flex", alignItems: "flex-start", gap: "1rem" }}>
              <Illumination size={44} letter={work.initial ?? `${work.id}`} />
              <div>
                <h3 className="card-title">{work.title}</h3>
                <p className="card-meta" style={{ fontStyle: "italic" }}>{work.titleEn}</p>
                <AttributionStatus book={work} />
                <p className="card-meta">
                  {/* An explicit countLabel wins even for a one-division work (Vol VIII ruling 136: De praeparatione ad Missam, "a prologue and 2 capitula"). */}
                  {work.distinctions.length > 1 || work.countLabel ? divisionCountLabel(work) : "One text"}
                  {work.pages ? ` · Quaracchi ${pageSpan(work.pages)}` : ""}
                </p>
              </div>
            </div>
          </div>
        </Link>
        </div>
      ))}
    </div>
  );
}
