import { ChangeDetectionStrategy, Component, signal } from '@angular/core';
import { Boton } from './components/boton/boton';

@Component({
  selector: 'app-root',
  imports: [Boton],
  templateUrl: './app.html',
  styleUrl: './app.css',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class App {
  protected readonly dark = signal(false);

  protected toggleDark(): void {
    this.dark.update((value) => !value);
    document.documentElement.classList.toggle('dark', this.dark());
  }
}
