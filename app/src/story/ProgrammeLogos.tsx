import cde from "@/assets/logos/web/cde.png";
import euCofunded from "@/assets/logos/web/eu-cofunded.png";
import plus from "@/assets/logos/web/plus.png";
import ubs from "@/assets/logos/web/ubs.svg";

/** The programme, its two universities and its funder (pipeline/logos.py makes the files) */
const logos = [
  {
    src: cde,
    alt: "Copernicus Master in Digital Earth",
    href: "https://master-cde.eu/",
    width: 325,
    height: 77,
  },
  {
    src: plus,
    alt: "Paris Lodron University of Salzburg",
    href: "https://www.plus.ac.at/",
    width: 305,
    height: 77,
  },
  {
    src: ubs,
    alt: "Université Bretagne Sud",
    href: "https://www.univ-ubs.fr/",
    width: 847,
    height: 457,
    tall: true,
  },
  // Not a link: it's the funding statement, and the EU's rules ask for it as is
  { src: euCofunded, alt: "Co-funded by the European Union", width: 360, height: 77 },
];

/** Pinned at the foot of the Journey's sidebar, under the chapters */
export function ProgrammeLogos() {
  return (
    <ul className="programme-logos" aria-label="Programme and universities">
      {logos.map(({ src, alt, href, width, height, tall }) => {
        const img = (
          <img src={src} alt={alt} width={width} height={height} data-tall={tall || undefined} />
        );
        return <li key={alt}>{href ? <a href={href}>{img}</a> : img}</li>;
      })}
    </ul>
  );
}
