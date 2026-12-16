import type { SpeciesCardProps } from "../types";

export function SpeciesCard({ species, onPick }: SpeciesCardProps) {
  return (
    <li>
      <article className="species-card">
        <div className="species-card-head">
          <h4 className="species-card-name">{species.name}</h4>
          {species.edition ? (
            <span className="badge">{species.edition}</span>
          ) : null}
          {species.third_party ? (
            <span className="badge third-party">Third-party</span>
          ) : null}
        </div>
        <p className="species-meta">
          {species.source}
          {species.publisher ? <> · {species.publisher}</> : null}
          {" · "}
          {species.creature_type}
        </p>
        <p className="species-card-desc">{species.description}</p>
        <p className="species-card-impl">
          <span>Creation</span>
          {species.character_creation_implications}
        </p>
        <div className="species-card-actions">
          <button
            type="button"
            className="button"
            onClick={() => onPick(species)}
          >
            Use this species
          </button>
        </div>
      </article>
    </li>
  );
}
