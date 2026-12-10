import { ChangeDetectionStrategy, Component, computed, input } from '@angular/core';

export type BotoVariant = 'primary' | 'secondary';

const BASE =
  'inline-flex min-h-12 items-center justify-center gap-2 rounded-full px-6 py-2.5 text-base font-semibold transition-colors focus-visible:outline-[3px] focus-visible:outline-offset-2 focus-visible:outline-primary disabled:cursor-not-allowed disabled:opacity-40';

const VARIANTS: Record<BotoVariant, string> = {
  primary: 'bg-primary text-on-primary hover:bg-primary/90',
  secondary: 'bg-secondary text-on-secondary hover:bg-secondary/90',
};

@Component({
  selector: 'app-boto',
  templateUrl: './boto.html',
  styleUrl: './boto.css',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class Boto {
  readonly variant = input<BotoVariant>('primary');
  readonly disabled = input(false);
  readonly type = input<'button' | 'submit' | 'reset'>('button');

  protected readonly classes = computed(() => `${BASE} ${VARIANTS[this.variant()]}`);
}
