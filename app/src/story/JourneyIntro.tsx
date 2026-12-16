import { Link } from "react-router-dom";
import avatar from "@/assets/about/molly-avatar.webp";
import cde from "@/assets/logos/web/cde.png";
import euCofunded from "@/assets/logos/web/eu-cofunded.png";
import plus from "@/assets/logos/web/plus.png";
import ubs from "@/assets/logos/web/ubs.svg";
import { profile } from "@/content/profile";
import { pages } from "@/routes";

/** The programme, its two universities and its funder (pipeline/logos.py makes the files) */
const logos = [
  {
    src: cde,
    alt: "Copernicus Master in Digital Earth",
    href: "https://master-cde.eu/",
    width: 108,
    height: 115,
    tall: true,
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

/**
 * Who I am, at a glance: pinned at the top of the Journey's sidebar so it's there
 * whichever chapter the page opens on. My name is in the site bar right above it.
 */
export function JourneyIntro() {
  return (
    <section className="journey-intro" aria-label="About me">
      {/* Decorative: the site bar above names who this is */}
      <img className="journey-intro-photo" src={avatar} alt="" width={256} height={256} />
      <div>
        <p className="journey-intro-pitch">{profile.intro.pitch}</p>
        <ul className="chips journey-intro-links" aria-label="More about me">
          <li>
            <Link to={pages.about.path}>About me</Link>
          </li>
          <li>
            <Link to={pages.projects.path}>Projects</Link>
          </li>
          {profile.linkedin && (
            <li>
              <a href={profile.linkedin} rel="me">
                LinkedIn
              </a>
            </li>
          )}
        </ul>
      </div>
      <ul className="journey-intro-logos" aria-label="Programme and universities">
        {logos.map(({ src, alt, href, width, height, tall }) => {
          const img = (
            <img
              src={src}
              alt={alt}
              width={width}
              height={height}
              data-tall={tall || undefined}
            />
          );
          return <li key={alt}>{href ? <a href={href}>{img}</a> : img}</li>;
        })}
      </ul>
    </section>
  );
}
